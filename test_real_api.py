
import unittest
import ipaddress

from ip_info import IPInfo


class TestRealAPIs(unittest.TestCase):

    def setUp(self):
        self.info = IPInfo()

    # Test real IPv4 API
    def test_real_ipv4(self):
        ip = self.info.get_ip("IPv4")

        print("\nReal IPv4:", ip)

        self.assertNotEqual(ip, "Not available")

        address = ipaddress.ip_address(ip)
        self.assertEqual(address.version, 4)

    # Test real IPv6 API
    def test_real_ipv6(self):
        ip = self.info.get_ip("IPv6")

        print("\nReal IPv6:", ip)

        if ip == "Not available":
            self.skipTest("IPv6 is not available on this network")

        address = ipaddress.ip_address(ip)
        self.assertEqual(address.version, 6)

    # Test real location and network API
    def test_real_details(self):
        self.info.ipv4 = self.info.get_ip("IPv4")
        self.info.ipv6 = self.info.get_ip("IPv6")

        result = self.info.get_details()

        print("\nReal details:", self.info.details)

        self.assertTrue(result)
        self.assertIn("country", self.info.details)
        self.assertIn("city", self.info.details)
        self.assertIn("isp", self.info.details)
        self.assertIn("timezone", self.info.details)


if __name__ == "__main__":
    unittest.main(verbosity=2)

