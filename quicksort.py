#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速排序算法实现
使用分治法，平均时间复杂度 O(n log n)
"""

import sys
import io

# 修复 Windows 控制台中文显示问题
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def quicksort(arr):
    """
    快速排序主函数

    参数:
        arr: 待排序的列表

    返回:
        排序后的新列表
    """
    if len(arr) <= 1:
        return arr

    # 选择中间元素作为基准值（pivot）
    pivot = arr[len(arr) // 2]

    # 分区：小于pivot的元素、等于pivot的元素、大于pivot的元素
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # 递归排序并合并
    return quicksort(left) + middle + quicksort(right)


def quicksort_inplace(arr, low=0, high=None):
    """
    原地快速排序（不创建新列表，直接修改原列表）

    参数:
        arr: 待排序的列表
        low: 起始索引
        high: 结束索引
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        # 分区操作
        pivot_index = partition(arr, low, high)

        # 递归排序左右两部分
        quicksort_inplace(arr, low, pivot_index - 1)
        quicksort_inplace(arr, pivot_index + 1, high)


def partition(arr, low, high):
    """
    分区函数：选择最后一个元素作为pivot，将小于pivot的元素放左边，大于的放右边

    返回:
        pivot的最终位置
    """
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def test_quicksort():
    """测试快速排序函数"""
    print("=" * 50)
    print("快速排序测试")
    print("=" * 50)

    # 测试用例
    test_cases = [
        ([64, 34, 25, 12, 22, 11, 90], "普通整数数组"),
        ([5, 2, 8, 1, 9, 3, 7, 4, 6], "1-9乱序数组"),
        ([1], "单元素数组"),
        ([], "空数组"),
        ([3, 3, 3, 3], "所有元素相同"),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], "逆序数组"),
        ([1, 2, 3, 4, 5], "已排序数组"),
        ([-5, -1, -8, -3, 0, 2, 4], "包含负数"),
        ([3.14, 2.71, 1.41, 0.5, 9.8], "浮点数数组"),
    ]

    print("\n【方法1：返回新列表的快速排序】")
    for arr, description in test_cases:
        original = arr.copy()
        result = quicksort(arr)
        print(f"\n{description}:")
        print(f"  原数组: {original}")
        print(f"  排序后: {result}")
        status = "[OK]" if result == sorted(original) else "[FAIL]"
        print(f"  验证: {status}")

    print("\n\n【方法2：原地排序的快速排序】")
    for arr, description in test_cases:
        original = arr.copy()
        test_arr = arr.copy()
        quicksort_inplace(test_arr)
        print(f"\n{description}:")
        print(f"  原数组: {original}")
        print(f"  排序后: {test_arr}")
        status = "[OK]" if test_arr == sorted(original) else "[FAIL]"
        print(f"  验证: {status}")

    # 性能测试
    print("\n\n【性能测试】")
    import random
    import time

    sizes = [100, 1000, 5000]
    for size in sizes:
        arr = [random.randint(1, 1000) for _ in range(size)]

        # 测试方法1
        start = time.time()
        result = quicksort(arr.copy())
        time1 = time.time() - start

        # 测试方法2
        test_arr = arr.copy()
        start = time.time()
        quicksort_inplace(test_arr)
        time2 = time.time() - start

        print(f"\n数组规模: {size}")
        print(f"  方法1耗时: {time1*1000:.3f} ms")
        print(f"  方法2耗时: {time2*1000:.3f} ms")

    print("\n" + "=" * 50)
    print("测试完成！")
    print("=" * 50)


if __name__ == "__main__":
    test_quicksort()
