from task1 import *

import unittest


class MyTestCase(unittest.TestCase):

    def test_lst_of_people(self):
        self.assertEqual(get_lst_of_people()[123].id, id[123])
        self.assertEqual(get_lst_of_people()[123].name, names[123])
        self.assertEqual(get_lst_of_people()[272].age_category, names[272])

    def test_people_details(self):
        self.assertEqual(get_peoples_details(get_lst_of_people()).count("|"), N - 1)


if __name__ == '__main__':
    unittest.main()
