# An implementation of ADT Map that uses a binary search tree as the
# underlying data structure.

# Some methods were adapted from methods in class BinarySearchTree in Lee and
# Hubbard's "Data Structures and Algorithms with Python", Section 6.5.1.

__author__ = 'Khalid Kayyem'
__student_number__ = '101277502'


class BSTMap:

    class _Node:
        def __init__(self, key: any, value: any, left: '_Node' = None, right: '_Node' = None) -> None:
            """Initialize a node containing a key, the value associated with
            the key, and links to the node's left and right children.
            """
            self.key = key
            self.value = value
            self.left = left
            self.right = right

        def __iter__(self):
            """Return an iterator that performs an inorder traversal of the
            tree rooted at this node, returning the keys.
            """
            if self.left is not None:
                for elem in self.left:
                    yield elem

            yield self.key

            if self.right is not None:
                for elem in self.right:
                    yield elem

    def __init__(self, iterable=[]) -> None:
        """Initialize this BSTMap.

        If no iterable is provided, the map is empty.
        Otherwise, initialize the map by inserting the key/value pairs
        provided by the iterable.

        Precondition: the iterable is a sequence of tuples, with each tuple
        containing one (key, value) pair.

        >>> map = BSTMap()
        >>> map
        {}

        # In this example each key/value pair is a tuple containing a
        # 6-digit student number (an int) and that student's letter grade
        # (a str).

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> grades
        {101156: 'A+', 111537: 'A+', 127118: 'B', }
        """
        self._root = None

        # Number of entries in the map; i.e., the number of key/value pairs.
        self._num_entries = 0

        for key, value in iterable:
            self[key] = value  # updates self._num_entries

    def __str__(self) -> str:
        """Return a string representation of this BSTMap (inorder traversal of
        the nodes), using the format: "{key_1: value_1, key_2: value_2, ...}"

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> str(grades)
        "{101156: 'A+', 111537: 'A+', 127118: 'B'}"
        """
        # Use repr(x) instead of str(x) in the list comprehension so that
        # elements of type str are enclosed in quotes.
        return "{{{0}}}".format(", ".join([repr(key) + ': ' + repr(self[key]) for key in self]))

    __repr__ = __str__

    def __iter__(self):
        """Return an iterator that performs an inorder traversal of the nodes
        in this BSTMap, returning the keys.

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> len(grades)
        3
        """
        if self._root is not None:
            return self._root.__iter__()
        else:
            # The tree is empty, so use an empty list's iterator
            # as the tree's iterator.
            return iter([])

    # New methods are inserted after this comment.

    def __getitem__(self, key: any) -> any:
        """Return the value associated with key in this BSTMap.

        Raises a KeyError if key is not in the map.

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> grades[101156]
        'A+'
        """
        def _get(node: 'BSTMap._Node', key: any) -> any:
            if node is None:
                raise KeyError(key)
            if key == node.key:
                return node.value
            elif key < node.key:
                return _get(node.left, key)
            else:
                return _get(node.right, key)
        return _get(self._root, key)

    def __setitem__(self, key: any, value: any) -> None:
        """Insert or update the key/value pair in this BSTMap.

        >>> grades = BSTMap()
        >>> grades[101156] = 'A+'
        >>> grades[101156]
        'A+'
        """
        def _set(node: 'BSTMap._Node', key: any, value: any) -> 'BSTMap._Node':
            """Insert x into the binary search tree rooted at node and
            return the reference to tree's root node.
            """
            if node is None:
                self._num_entries += 1
                return BSTMap._Node(key, value)
            if key == node.key:
                node.value = value
            elif key < node.key:
                node.left = _set(node.left, key, value)
            else:
                node.right = _set(node.right, key, value)
            return node

        self._root = _set(self._root, key, value)

    def __len__(self) -> int:
        """Return the number of key/value pairs in the BSTMap.

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> len(grades)
        3
        """
        return self._num_entries

    def __contains__(self, key: any) -> bool:
        """Return True if key is in this BSTMap; otherwise, return False.

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> 101156 in grades
        True
        >>> 12345 in grades
        False
        """
        def _contains(node: 'BSTMap._Node', key: any) -> bool:
            """Return True if x is in the binary search tree rooted at
            node; otherwise, return False.

            >>> pencil_case = BSTMap([('pencils', 4), ('erasers', 2), ('pens', 3)])
            >>> 'pencils' in pencil_case
            True
            >>> 'rulers' in pencil_case
            False
            """
            if node is None:
                return False

            if key == node.key:
                return True

            elif key < node.key:
                return _contains(node.left, key)
            else:
                return _contains(node.right, key)

        return _contains(self._root, key)

    def get(self, key: any, default: any = None) -> any:
        """Return the value associated with key if key is in the map; otherwise,
        return default. If default is not provided, returns None.

        >>> grades = BSTMap([(111537, 'A+'), (101156, 'A+'), (127118, 'B')])
        >>> grades.get(101156)
        'A+'
        >>> grades.get(12345, 'Not Found')
        'Not Found'
        """
        try:
            return self[key]
        except KeyError:
            return default
