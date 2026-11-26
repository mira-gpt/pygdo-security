import unittest

from gdo.security.module_security import module_security


class BaselineConfigTest(unittest.TestCase):
    def test_full_hashes_and_empty_baseline_are_accepted(self):
        field = module_security().gdo_module_config()[0]
        self.assertEqual('security_etc_git_commit_hash', field.get_name())
        self.assertTrue(field.validate(None))
        self.assertTrue(field.validate('a' * 40))
        self.assertTrue(field.validate('B' * 64))
