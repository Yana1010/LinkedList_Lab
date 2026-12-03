
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def print_list(head):
    values = []
    current = head

    while current:
        values.append(current.val)
        current = current.next

    print(values)


def merge_two_lists(list1, list2):
    dummy = ListNode()
    current = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next

        current = current.next

    current.next = list1 if list1 else list2

    return dummy.next


def delete_duplicates(head):
    current = head

    while current and current.next:
        if current.val == current.next.val:
            current.next = current.next.next
        else:
            current = current.next

    return head


def has_cycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


def reverse_list(head):
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


def reorder_list(head):
    if not head or not head.next:
        return head

    slow = head
    fast = head

    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    second = reverse_list(slow.next)
    slow.next = None

    first = head

    while second:
        first_next = first.next
        second_next = second.next

        first.next = second
        second.next = first_next

        first = first_next
        second = second_next

    return head


def delete_node(node):
    node.val = node.next.val
    node.next = node.next.next


def double_number(head):
    head = reverse_list(head)

    current = head
    carry = 0

    while current:
        value = current.val * 2 + carry
        current.val = value % 10
        carry = value // 10

        if current.next is None and carry:
            current.next = ListNode(carry)
            carry = 0

        current = current.next

    return reverse_list(head)


def merge_k_lists(lists):
    if not lists:
        return None

    interval = 1

    while interval < len(lists):
        for i in range(0, len(lists) - interval, interval * 2):
            lists[i] = merge_two_lists(
                lists[i],
                lists[i + interval]
            )

        interval *= 2

    return lists[0]


def reverse_k_group(head, k):
    if k == 1:
        return head

    dummy = ListNode(0)
    dummy.next = head
    group_previous = dummy

    while True:
        kth = group_previous

        for _ in range(k):
            kth = kth.next

            if kth is None:
                return dummy.next

        group_next = kth.next
        previous = group_next
        current = group_previous.next

        while current != group_next:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        old_start = group_previous.next
        group_previous.next = kth
        group_previous = old_start


def partition_list(head, x):
    less_dummy = ListNode()
    greater_dummy = ListNode()

    less = less_dummy
    greater = greater_dummy

    current = head

    while current:
        if current.val < x:
            less.next = current
            less = less.next
        else:
            greater.next = current
            greater = greater.next

        current = current.next

    greater.next = None
    less.next = greater_dummy.next

    return less_dummy.next


def main():
    print("ЛАБОРАТОРНА РОБОТА: ПОВ'ЯЗАНИЙ СПИСОК")
    print()

    print("1. Об'єднати два відсортовані списки:")
    list1 = create_list([1, 2, 4])
    list2 = create_list([1, 3, 4])
    result = merge_two_lists(list1, list2)
    print_list(result)

    print("\n2. Видалити дублікати:")
    head = create_list([1, 1, 2, 3, 3])
    result = delete_duplicates(head)
    print_list(result)

    print("\n3. Перевірити наявність циклу:")
    head = create_list([3, 2, 0, -4])
    head.next.next.next.next = head.next
    print(has_cycle(head))

    print("\n4. Перевпорядкувати список:")
    head = create_list([1, 2, 3, 4, 5])
    result = reorder_list(head)
    print_list(result)

    print("\n5. Видалити вузол:")
    head = create_list([4, 5, 1, 9])
    node = head.next
    delete_node(node)
    print_list(head)

    print("\n6. Подвоїти число:")
    head = create_list([1, 8, 9])
    result = double_number(head)
    print_list(result)

    print("\n7. Об'єднати k відсортованих списків:")
    lists = [
        create_list([1, 4, 5]),
        create_list([1, 3, 4]),
        create_list([2, 6])
    ]
    result = merge_k_lists(lists)
    print_list(result)

    print("\n8. Розвернути вузли в k-групі:")
    head = create_list([1, 2, 3, 4, 5])
    result = reverse_k_group(head, 2)
    print_list(result)

    print("\n9. Розділити список:")
    head = create_list([1, 4, 3, 2, 5, 2])
    result = partition_list(head, 3)
    print_list(result)


if __name__ == "__main__":
    main()
