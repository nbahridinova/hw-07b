# -*- coding: utf-8 -*-
"""
Updated unit tests for classifyTriangle()
"""

import unittest

from Triangle import classifyTriangle

class TestTriangles(unittest.TestCase):

    def testRightTriangleA(self): 
        self.assertEqual(classifyTriangle(3, 4, 5),'Right','3,4,5 is a Right triangle')

    def testRightTriangleB(self): 
        self.assertEqual(classifyTriangle(5, 3, 4),'Right','5,3,4 is a Right triangle')
    
    def testRightTriangleC(self):
        self.assertEqual(classifyTriangle(4, 5, 3), 'Right', '4,5,3 is a Right triangle')
        


    def testEquilateralTriangle(self): 
        self.assertEqual(classifyTriangle(1, 1, 1),'Equilateral','1,1,1 should be Equilateral')
    
    def testEquilateralLarger(self):
        self.assertEqual(classifyTriangle(10, 10, 10),'Equilateral','10,10,10 should be Equilateral')



    def testIsocelesA(self):
        self.assertEqual(classifyTriangle(5, 5, 8), 'Isoceles','5,5,8 should be Isoceles')
    
    def testIsocelesB(self):
        self.assertEqual(classifyTriangle(5, 8, 5), 'Isoceles','5,8,5 should be Isoceles')
    
    def testIsocelesC(self):
        self.assertEqual(classifyTriangle(8, 5, 5), 'Isoceles','8,5,5 should be Isoceles')
    


    def testScaleneA(self):
        self.assertEqual(classifyTriangle(4, 5, 6), 'Scalene', '4,5,6 should be Scalene')
    
    def testScaleneB(self):
        self.assertEqual(classifyTriangle(6, 7, 8), 'Scalene', '6,7,8 should be Scalene')
    

    #Not triangle tests
    def testNotATriangleA(self):
        self.assertEqual(classifyTriangle(1, 2, 3), 'NotATriangle', '1,2,3, is not a triangle')
    
    def testNotATriangleB(self):
        self.assertEqual(classifyTriangle(2, 3, 5), 'NotATriangle', '2,3,5, is not a triangle')

    def testNotATriangleC(self):
        self.assertEqual(classifyTriangle(10, 1, 1), 'NotATriangle', '10,1,1, is not a triangle')
    

    #Invalid input tests
    def testInvalidZeroA(self):
        self.assertEqual(classifyTriangle(0, 4, 5), 'InvalidInput', '0,4,5 is an InvalidInput')
    
    def testInvalidZeroB(self):
        self.assertEqual(classifyTriangle(4, 0, 5), 'InvalidInput', '4,0,5 is an InvalidInput')

    def testInvalidZeroC(self):
        self.assertEqual(classifyTriangle(4, 5, 0), 'InvalidInput', '4,5,0 is an InvalidInput')
    

    def testInvalidNegativeA(self):
        self.assertEqual(classifyTriangle(-1, 4, 5), 'InvalidInput', '-1,4,5 is an InvalidInput')
    
    def testInvalidNegativeB(self):
        self.assertEqual(classifyTriangle(4, -1, 5), 'InvalidInput', '4,-1,5 is an InvalidInput')
    
    def testInvalidNegativeC(self):
        self.assertEqual(classifyTriangle(4, 5, -1), 'InvalidInput', '4,5,-1 is an InvalidInput')
    
    #Invalid input test >200
    def testInvalidTooLargeA(self):
        self.assertEqual(classifyTriangle(201, 4, 5), 'InvalidInput', '201, 4, 5 is an InvalidInput')
    
    def testInvalidTooLargeB(self):
        self.assertEqual(classifyTriangle(4, 201, 5), 'InvalidInput', '4, 201, 5 is an InvalidInput')
    
    def testInvalidTooLargeC(self):
        self.assertEqual(classifyTriangle(4, 5, 201), 'InvalidInput', '4, 5, 201 is an InvalidInput')
    
    #Invalid input test for non-integers
    def testInvalidFloat(self):
        self.assertEqual(classifyTriangle(3.5, 4, 5), 'InvalidInput', '3.5,4,5 is an InvalidInput')

    def testInvalidString(self):
        self.assertEqual(classifyTriangle("3", 4, 5), 'InvalidInput', '"3",4,5 is an InvalidInput')

if __name__ == '__main__':
    unittest.main()

