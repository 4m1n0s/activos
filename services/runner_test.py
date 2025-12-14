import unittest
import subprocess
import platform
import json
from unittest.mock import patch, MagicMock
from services.runner import Runner


class TestRunner(unittest.TestCase):
    
    def setUp(self):
        self.runner = Runner()
    
    def test_platform_darwin(self):
        with patch('platform.system', return_value='Darwin'):
            runner = Runner()
            self.assertEqual(runner.platform(), "macos")
    
    def test_platform_windows(self):
        with patch('platform.system', return_value='Windows'):
            runner = Runner()
            self.assertEqual(runner.platform(), "windows")
    
    def test_platform_linux(self):
        with patch('platform.system', return_value='Linux'):
            runner = Runner()
            self.assertEqual(runner.platform(), "linux")
    
    def test_platform_unsupported(self):
        with patch('platform.system', return_value='Unknown'):
            runner = Runner()
            with self.assertRaises(RuntimeError):
                runner.platform()
    
    @patch('services.runner.subprocess.run')
    @patch('os.path.exists', return_value=True)
    @patch('services.runner.base_path')
    def test_run_binary_success(self, mock_base_path, mock_exists, mock_subprocess):
        mock_base_path.return_value = "/test/path"
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "test output"
        mock_result.stderr = ""
        mock_subprocess.return_value = mock_result
        
        with patch.object(self.runner, 'platform', return_value='macos'):
            returncode, stdout, stderr = self.runner.run_binary("test_binary", ["arg1"])
            
            self.assertEqual(returncode, 0)
            self.assertEqual(stdout, "test output")
            self.assertEqual(stderr, "")
    
    @patch('services.runner.subprocess.run')
    @patch('os.path.exists', return_value=True)
    @patch('services.runner.base_path')
    def test_run_binary_windows_exe(self, mock_base_path, mock_exists, mock_subprocess):
        mock_base_path.return_value = "/test/path"
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "test output"
        mock_result.stderr = ""
        mock_subprocess.return_value = mock_result
        
        with patch.object(self.runner, 'platform', return_value='windows'):
            returncode, stdout, stderr = self.runner.run_binary("test_binary")
            
            self.assertEqual(returncode, 0)
            mock_subprocess.assert_called_once()
            call_args = mock_subprocess.call_args[0][0]
            self.assertTrue(call_args[0].endswith("test_binary.exe"))
    
    @patch('os.path.exists', return_value=False)
    @patch('services.runner.base_path')
    def test_run_binary_not_found(self, mock_base_path, mock_exists):
        mock_base_path.return_value = "/test/path"
        
        with patch.object(self.runner, 'platform', return_value='macos'):
            with self.assertRaises(FileNotFoundError):
                self.runner.run_binary("nonexistent_binary")
    
    @patch('services.runner.subprocess.run')
    @patch('os.path.exists', return_value=True)
    @patch('services.runner.base_path')
    def test_run_binary_timeout(self, mock_base_path, mock_exists, mock_subprocess):
        mock_base_path.return_value = "/test/path"
        mock_subprocess.side_effect = subprocess.TimeoutExpired("cmd", 10)
        
        returncode, stdout, stderr = self.runner.run_binary("test_binary")
        
        self.assertEqual(returncode, -1)
        self.assertEqual(stdout, "")
        self.assertEqual(stderr, "Command timed out")
    
    @patch.object(Runner, 'run_binary')
    def test_ideviceinfo_binary_success(self, mock_run_binary):
        mock_run_binary.return_value = (0, "UniqueDeviceID: 00008030-000110EA3644802E\nProductType: iPhone12,3\nProductVersion: 26.1\nSerialNumber: C39ZL0L9N6Y9\n", "")
        
        returncode, stdout, stderr = self.runner._ideviceinfo_binary()
        
        self.assertEqual(returncode, 0)
        data = json.loads(stdout)
        self.assertEqual(data["Identifier"], "00008030-000110EA3644802E")
        self.assertEqual(data["ProductType"], "iPhone12,3")
        self.assertEqual(data["ProductVersion"], "26.1")
        self.assertEqual(data["SerialNumber"], "C39ZL0L9N6Y9")
        self.assertEqual(len(data), 4)
    
    @patch.object(Runner, 'run_binary')
    def test_ideviceinfo_binary_failure(self, mock_run_binary):
        mock_run_binary.return_value = (1, "", "binary error")
        
        returncode, stdout, stderr = self.runner._ideviceinfo_binary()
        
        self.assertEqual(returncode, 1)
        self.assertEqual(stdout, "")
        self.assertEqual(stderr, "binary error")
    
    @patch('services.runner.subprocess.run')
    def test_ideviceinfo_mobile_with_udid(self, mock_subprocess):
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = '{"UniqueDeviceID": "00008030-000110EA3644802E", "ProductType": "iPhone12,3", "ProductVersion": "26.1", "SerialNumber": "C39ZL0L9N6Y9"}'
        mock_result.stderr = ""
        mock_subprocess.return_value = mock_result
        
        returncode, stdout, stderr = self.runner._ideviceinfo_mobile(["-u", "test123"])
        
        self.assertEqual(returncode, 0)
        mock_subprocess.assert_called_once()
        call_args = mock_subprocess.call_args[0][0]
        self.assertIn("--udid", call_args)
        self.assertIn("test123", call_args)
        self.assertIn("lockdown", call_args)
        self.assertIn("get", call_args)
        data = json.loads(stdout)
        self.assertEqual(data["Identifier"], "00008030-000110EA3644802E")
        self.assertEqual(len(data), 4)
    
    @patch('services.runner.subprocess.run')
    def test_ideviceinfo_mobile_without_udid(self, mock_subprocess):
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = '{"UniqueDeviceID": "00008030-000110EA3644802E", "ProductType": "iPhone12,3", "ProductVersion": "26.1", "SerialNumber": "C39ZL0L9N6Y9"}'
        mock_result.stderr = ""
        mock_subprocess.return_value = mock_result
        
        returncode, stdout, stderr = self.runner._ideviceinfo_mobile()
        
        self.assertEqual(returncode, 0)
        mock_subprocess.assert_called_once()
        call_args = mock_subprocess.call_args[0][0]
        self.assertNotIn("--udid", call_args)
        data = json.loads(stdout)
        self.assertEqual(len(data), 4)
    
    @patch('services.runner.subprocess.run')
    def test_ideviceinfo_mobile_json_parse_error(self, mock_subprocess):
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "invalid json"
        mock_result.stderr = ""
        mock_subprocess.return_value = mock_result
        
        returncode, stdout, stderr = self.runner._ideviceinfo_mobile()
        
        self.assertEqual(returncode, -1)
        self.assertIn("Failed to parse device info", stderr)
    
    @patch.object(Runner, '_ideviceinfo_mobile')
    def test_run_mobile_ideviceinfo(self, mock_ideviceinfo_mobile):
        mock_ideviceinfo_mobile.return_value = (0, '{"Identifier": "test"}', "")
        
        returncode, stdout, stderr = self.runner.run_mobile("ideviceinfo", ["-u", "test"])
        
        mock_ideviceinfo_mobile.assert_called_once_with(["-u", "test"], 10)
        self.assertEqual(returncode, 0)
    
    @patch('services.runner.subprocess.run')
    def test_run_mobile_other_operation(self, mock_subprocess):
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "output"
        mock_result.stderr = ""
        mock_subprocess.return_value = mock_result
        
        returncode, stdout, stderr = self.runner.run_mobile("lockdown", ["info"])
        
        self.assertEqual(returncode, 0)
        mock_subprocess.assert_called_once()
        call_args = mock_subprocess.call_args[0][0]
        self.assertIn("pymobiledevice3", call_args)
        self.assertIn("lockdown", call_args)
    
    @patch.object(Runner, '_ideviceinfo_binary')
    def test_run_ideviceinfo_binary_success(self, mock_ideviceinfo_binary):
        mock_ideviceinfo_binary.return_value = (0, '{"Identifier": "test"}', "")
        
        returncode, stdout, stderr = self.runner.run("ideviceinfo")
        
        self.assertEqual(returncode, 0)
        self.assertEqual(stdout, '{"Identifier": "test"}')
        mock_ideviceinfo_binary.assert_called_once_with([], 10)
    
    @patch.object(Runner, '_ideviceinfo_mobile')
    @patch.object(Runner, '_ideviceinfo_binary')
    def test_run_ideviceinfo_binary_failure_fallback(self, mock_ideviceinfo_binary, mock_ideviceinfo_mobile):
        mock_ideviceinfo_binary.return_value = (1, "", "binary failed")
        mock_ideviceinfo_mobile.return_value = (0, '{"Identifier": "test"}', "")
        
        returncode, stdout, stderr = self.runner.run("ideviceinfo")
        
        self.assertEqual(returncode, 0)
        self.assertEqual(stdout, '{"Identifier": "test"}')
        mock_ideviceinfo_binary.assert_called_once_with([], 10)
        mock_ideviceinfo_mobile.assert_called_once_with([], 10)
    
    @patch.object(Runner, 'run_binary')
    def test_run_other_binary_success(self, mock_run_binary):
        mock_run_binary.return_value = (0, "binary output", "")
        
        returncode, stdout, stderr = self.runner.run("other_binary")
        
        self.assertEqual(returncode, 0)
        self.assertEqual(stdout, "binary output")
        mock_run_binary.assert_called_once()
    
    @patch.object(Runner, 'run_mobile')
    @patch.object(Runner, 'run_binary')
    def test_run_other_binary_failure_fallback(self, mock_run_binary, mock_run_mobile):
        mock_run_binary.return_value = (1, "", "binary failed")
        mock_run_mobile.return_value = (0, "mobile output", "")
        
        returncode, stdout, stderr = self.runner.run("other_binary")
        
        self.assertEqual(returncode, 0)
        self.assertEqual(stdout, "mobile output")
        mock_run_binary.assert_called_once()
        mock_run_mobile.assert_called_once_with("other_binary", [], 10)
    
    @patch.object(Runner, 'run_mobile')
    @patch.object(Runner, 'run_binary')
    def test_run_with_custom_operation(self, mock_run_binary, mock_run_mobile):
        mock_run_binary.return_value = (1, "", "binary failed")
        mock_run_mobile.return_value = (0, "mobile output", "")
        
        returncode, stdout, stderr = self.runner.run("binary_name", operation="custom_op")
        
        mock_run_mobile.assert_called_once_with("custom_op", [], 10)


if __name__ == '__main__':
    unittest.main()
