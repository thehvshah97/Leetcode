"""Unit tests covering core solutions, merged duplicates, and bug fixes."""

import unittest

from solutions.arrays.majority_element import MajorityNumber
from solutions.arrays.majority_element_ii import MajorityElement
from solutions.arrays.max_subarray import MaxSubArray
from solutions.arrays.next_permutation import NextPermutation
from solutions.arrays.pascals_triangle import PascalTriangle
from solutions.backtracking.n_queens import NQueens
from solutions.binary_search.binary_search import BinarySearch
from solutions.binary_search.search_matrix import SearchMatrix
from solutions.bit_manipulation.add_binary import AddBinary
from solutions.bit_manipulation.single_number import SingleNumber
from solutions.design.leaderboard import LeaderBoard
from solutions.dynamic_programming.cherry_pickup_ii import CherryPickup2
from solutions.dynamic_programming.climbing_stairs import ClimbingStairs
from solutions.dynamic_programming.coin_change import CoinChange
from solutions.dynamic_programming.frog_jump import FrogJump
from solutions.dynamic_programming.house_robber import HouseRobber
from solutions.dynamic_programming.house_robber_ii import HouseRobber2
from solutions.dynamic_programming.knapsack import Knapsack
from solutions.dynamic_programming.longest_increasing_subsequence import (
    LongestIncreasingSubsequence,
)
from solutions.dynamic_programming.longest_palindromic_substring import (
    LongestPalindromicSubstring,
)
from solutions.dynamic_programming.minimum_path_sum import MinimumPathSum
from solutions.dynamic_programming.rod_cutting import RodCutting
from solutions.dynamic_programming.unbounded_knapsack import UnboundedKnapsack
from solutions.dynamic_programming.unique_paths import UniquePaths
from solutions.dynamic_programming.unique_paths_ii import UniquePaths2
from solutions.dynamic_programming.unique_paths_triangle import UniquePathsTriangle
from solutions.greedy.minimum_coins import MinimumCoins
from solutions.hash_map.two_sum import TwoSum
from solutions.heaps.kth_largest_element import KthLargestElement
from solutions.intervals.merge_overlapping_intervals import MergeOverlappingIntervals
from solutions.math.palindrome_number import IsPalindrome
from solutions.math.plus_one import PlusOne
from solutions.math.pow_x_n import Power
from solutions.matrix.rotate_matrix import RotateMatrix
from solutions.misc.paypal_assessment import PayPal
from solutions.sorting.count_inversions import CountInversions
from solutions.sorting.merge_sort import Sort
from solutions.sorting.sort_colors import SortColors
from solutions.stack.valid_parentheses import ValidParentheses
from solutions.strings.longest_common_prefix import LongestCommonPrefix
from solutions.strings.longest_substring_without_repeating_chars import (
    LongestSubstringWithoutRepeatingChars,
)
from solutions.strings.multiply_strings import MultiplyStrings
from solutions.trees.giving_tree_of_errors import GivingTreeOfError


class TestArraysAndSorting(unittest.TestCase):
    def test_max_subarray(self) -> None:
        self.assertEqual(MaxSubArray().maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)

    def test_majority_element(self) -> None:
        sol = MajorityNumber()
        self.assertEqual(sol.majorityElementSorting([3, 3, 4]), 3)
        self.assertEqual(sol.majorityElementOptimized([3, 3, 4]), 3)

    def test_majority_element_ii(self) -> None:
        sol = MajorityElement()
        self.assertEqual(sorted(sol.majorityElementNaive([2, 2, 1, 3])), [2])
        self.assertEqual(sorted(sol.majorityElementOptimized([2, 2, 1, 3])), [2])

    def test_next_permutation_and_permutations(self) -> None:
        sol = NextPermutation()
        nums = [3, 2, 1]
        sol.nextPermutation(nums)
        self.assertEqual(nums, [1, 2, 3])
        nums2 = [1, 2, 3]
        sol.nextPermutation(nums2)
        self.assertEqual(nums2, [1, 3, 2])
        perms: list[list[int]] = []
        sol.findPermutations(0, [1, 2, 3], perms)
        self.assertEqual(len(perms), 6)

    def test_pascals_triangle(self) -> None:
        self.assertEqual(
            PascalTriangle().generate(5),
            [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]],
        )

    def test_count_inversions_all_approaches_match(self) -> None:
        sol = CountInversions()
        data = [5, 3, 2, 1, 4]
        expected = sol.bruteForce(data)
        self.assertEqual(expected, 7)
        self.assertEqual(sol.mergeSort(data.copy(), 0, len(data) - 1), expected)
        self.assertEqual(sol.countInversion(data.copy()), expected)

    def test_merge_sort_and_sort_colors(self) -> None:
        arr = [4, 2, 1, 3]
        Sort().mergeSort(arr)
        self.assertEqual(arr, [1, 2, 3, 4])
        colors = [2, 0, 2, 1, 1, 0]
        SortColors().countColors(colors)
        self.assertEqual(colors, [0, 0, 1, 1, 2, 2])

    def test_rotate_matrix_and_merge_intervals(self) -> None:
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        RotateMatrix().rotateMatrix(matrix)
        self.assertEqual(matrix, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])
        self.assertEqual(
            MergeOverlappingIntervals().mergeOptimal([[1, 3], [2, 6], [8, 10], [15, 18]]),
            [[1, 6], [8, 10], [15, 18]],
        )


class TestDynamicProgramming(unittest.TestCase):
    def test_knapsack_all_approaches_match(self) -> None:
        sol = Knapsack()
        weights, values, cap = [1, 2, 4, 5], [5, 4, 8, 6], 5
        rec = sol.recursionCalling(weights, values, cap)
        memo = sol.dynamicProgrammingCalling(weights, values, cap)
        tab = sol.dynamicProgrammingTabulation(weights, values, cap)
        self.assertEqual(rec, 13)
        self.assertEqual(memo, rec)
        self.assertEqual(tab, rec)

    def test_unbounded_knapsack_and_rod_cutting(self) -> None:
        uk = UnboundedKnapsack()
        self.assertEqual(uk.dynamicProgrammingTabulation([5, 10, 20], [7, 2, 4], 15, 3), 21)
        self.assertEqual(uk.dynamicProgrammingTabulationSpace([5, 10, 20], [7, 2, 4], 15, 3), 21)
        rc = RodCutting()
        self.assertEqual(rc.dynamicProgrammingTabulation([3, 5, 6, 7, 10, 12], 6), 18)
        self.assertEqual(rc.dynamicProgrammingTabulationSpace([3, 5, 6, 7, 10, 12], 6), 18)

    def test_unique_paths_variants(self) -> None:
        up = UniquePaths()
        self.assertEqual(up.uniquePathsRecursionCalling(3, 4), 10)
        self.assertEqual(up.uniquePathsMemoizationCalling(3, 4), 10)
        self.assertEqual(up.uniquePathsTabulation(3, 4), 10)
        self.assertEqual(UniquePaths2().uniquePathsTabulation(1, 2, [[1, 0]]), 0)
        tri = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
        upt = UniquePathsTriangle()
        self.assertEqual(upt.uniquePathsRecursionCalling(tri), 11)
        self.assertEqual(upt.uniquePathsMemoizationCalling(tri), 11)
        self.assertEqual(upt.uniquePathsTabulation(tri), 11)

    def test_minimum_path_sum_and_cherry_pickup(self) -> None:
        mps = MinimumPathSum()
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        self.assertEqual(mps.minPathSumRecursionCalling(grid), 7)
        self.assertEqual(mps.minPathSumMemoizationCalling(grid), 7)
        self.assertEqual(mps.minPathSumTabulation(grid), 7)
        cp = CherryPickup2()
        cherries = [[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]
        self.assertEqual(cp.cherryPickupRecursionCalling(cherries), 24)
        self.assertEqual(cp.cherryPickupMemoizationCalling(cherries), 24)

    def test_longest_increasing_subsequence(self) -> None:
        sol = LongestIncreasingSubsequence()
        nums = [10, 9, 2, 5, 3, 7, 101, 18]
        self.assertEqual(sol.recursionCalling(nums), 4)
        self.assertEqual(sol.memoizationCalling(nums), 4)
        self.assertEqual(sol.tabulation(nums), 4)
        self.assertEqual(sol.patienceSorting(nums), 4)
        self.assertEqual(sol.patienceSorting([]), 0)

    def test_longest_palindromic_substring(self) -> None:
        sol = LongestPalindromicSubstring()
        self.assertIn(sol.longestPalindrome("babad"), {"bab", "aba"})
        self.assertEqual(sol.longestPalindrome("cbbd"), "bb")
        self.assertEqual(sol.longestPalindrome(""), "")
        self.assertEqual(sol.longestPalindromeLengthDP("babad"), 3)
        self.assertEqual(sol.longestPalindromeLengthDP("aacabdkacaa"), 3)

    def test_climbing_stairs_frog_jump_house_robber_coin_change(self) -> None:
        cs = ClimbingStairs()
        self.assertEqual(cs.climbing_stairs_recursion(5, 0), cs.climbing_stairs_tabulation(5))
        fj = FrogJump()
        heights = [30, 10, 60, 10, 60, 50]
        self.assertEqual(fj.recursion(heights, len(heights) - 1), 40)
        self.assertEqual(fj.dynamicProgramming(heights, len(heights) - 1), 40)
        self.assertEqual(fj.dynamicProgrammingOptimized(heights, len(heights) - 1), 40)
        hr = HouseRobber()
        houses = [2, 7, 9, 3, 1]
        self.assertEqual(hr.recursion(len(houses) - 1, houses), 12)
        self.assertEqual(hr.dynamicProgrammingMemoization(len(houses) - 1, houses, [-1] * len(houses)), 12)
        self.assertEqual(hr.dynamicProgrammingTabulation(houses), 12)
        self.assertEqual(hr.dynamicProgrammingTabulationSpaceOptimized(houses), 12)
        self.assertEqual(HouseRobber2().dynamicProgrammingCalling([2, 3, 2]), 3)
        self.assertEqual(CoinChange().dynamicProgrammingTabulation([1, 2, 5], 11), 3)


class TestOtherTopics(unittest.TestCase):
    def test_binary_search_and_search_matrix(self) -> None:
        self.assertEqual(BinarySearch.search([-1, 0, 3, 5, 9, 12], 9), 4)
        self.assertTrue(SearchMatrix().searchMatrixFlatten([[1, 3, 5], [10, 11, 16]], 11))

    def test_strings_and_stack(self) -> None:
        self.assertTrue(ValidParentheses.validParentheses("({[]})"))
        self.assertFalse(ValidParentheses.validParentheses("([)]"))
        self.assertEqual(LongestCommonPrefix.longestcommonprefix(["flower", "flow", "flight"]), "fl")
        self.assertEqual(LongestSubstringWithoutRepeatingChars.longestSubstringWithoutRepeatingChars("abcabcbb"), 3)
        self.assertEqual(MultiplyStrings.multiply("12", "13"), "156")

    def test_math_bits_hash_heap_greedy_backtracking(self) -> None:
        self.assertEqual(sorted(TwoSum.twosum([3, 3], 6)), [0, 1])
        self.assertEqual(AddBinary.addBinary("11", "1"), "100")
        self.assertEqual(SingleNumber().findSingleNumber([4, 1, 2, 1, 2]), 4)
        self.assertTrue(IsPalindrome.ispalindrome(121))
        self.assertFalse(IsPalindrome.ispalindrome(-121))
        self.assertEqual(PlusOne.plusOne([1, 2, 9]), [1, 3, 0])
        self.assertEqual(Power().myPowOptimized(2.0, 10), 1024.0)
        self.assertEqual(KthLargestElement().findKthLargest([1, 2, 4, 6, 5, 3], 3), 4)
        self.assertEqual(len(NQueens().solveNQueens(4)), 2)
        self.assertEqual(MinimumCoins().greedy([1, 2, 5, 10, 20, 50], 49), 5)

    def test_design_misc_and_trees(self) -> None:
        lb = LeaderBoard()
        lb.addScore(1, 73)
        lb.addScore(2, 56)
        lb.addScore(3, 39)
        self.assertEqual(lb.topK(2), 129)
        lb.resetScore(1)
        self.assertEqual(lb.topK(1), 56)
        self.assertEqual(PayPal.wholeMinute([10, 50, 90, 30]), 2)
        tree = GivingTreeOfError()
        adj = tree.parseInput("(A,B) (A,C) (B,D)")
        self.assertIsInstance(adj, dict)
        self.assertEqual(tree.multipleRoots(adj), "(A(B(D))(C))")


if __name__ == "__main__":
    unittest.main()
