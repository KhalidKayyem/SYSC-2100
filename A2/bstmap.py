# An implementation of ADT Map that uses a binary search tree (BST)
# as the underlying data structure.
#
# Adapted in part from Lee and Hubbard's "Data Structures and Algorithms with Python", Section 6.5.1

__author__ = 'Khalid Kayyem'
__student_number__ = '101277502'


class BSTMap:

    class _Node:
        def __init__(self, key: any, value: any, left: '_Node' = None, right: '_Node' = None) -> None:
            """Initialize a node with a key, its associated value,
            and optional links to left and right children.
            """
            self.key = key
            self.value = value
            self.left = left
            self.right = right

        def __iter__(self):
            """Perform an inorder traversal of the tree rooted at this node,
            yielding the keys in sorted order.
            """
            if self.left is not None:
                for elem in self.left:
                    yield elem
            yield self.key
            if self.right is not None:
                for elem in self.right:
                    yield elem

    def __init__(self, iterable=[]) -> None:
        """Initialize a BSTMap. If no iterable is given, the map is empty.

        If provided, the iterable should be a list of (key, value) pairs.

        >>> scores = BSTMap([(123, 'A'), (456, 'B')])
        >>> scores
        {123: 'A', 456: 'B'}
        """
        self._root = None
        self._num_entries = 0

        for key, value in iterable:
            self[key] = value

    def __str__(self) -> str:
        """Return a string of key-value pairs in sorted key order.

        >>> BSTMap([(3, 'C'), (1, 'A'), (2, 'B')])
        {1: 'A', 2: 'B', 3: 'C'}
        """
        return "{{{}}}".format(", ".join([repr(k) + ": " + repr(self[k]) for k in self]))

    __repr__ = __str__

    def __iter__(self):
        """Return an iterator over keys in the map (sorted order)."""
        if self._root is not None:
            return self._root.__iter__()
        else:
            return iter([])

    def __getitem__(self, key: any) -> any:
        """Return the value associated with key, or raise KeyError if missing.

        >>> data = BSTMap([(100, 'X'), (200, 'Y')])
        >>> data[200]
        'Y'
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
        """Insert or update the key-value pair in the map.

        >>> m = BSTMap()
        >>> m[5] = 'five'
        >>> m[5]
        'five'
        """
        def _set(node: 'BSTMap._Node', key: any, value: any) -> 'BSTMap._Node':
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
        """Return the number of key-value pairs in the map.

        >>> bst = BSTMap([(1, 'a'), (2, 'b')])
        >>> len(bst)
        2
        """
        return self._num_entries

    def __contains__(self, key: any) -> bool:
        """Return True if the key exists in the map, False otherwise.

        >>> test = BSTMap([(10, 'ok')])
        >>> 10 in test
        True
        >>> 99 in test
        False
        """
        def _contains(node: 'BSTMap._Node', key: any) -> bool:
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
        """Return the value for key if found, otherwise return default.

        >>> m = BSTMap([('apple', 1)])
        >>> m.get('apple')
        1
        >>> m.get('banana', 0)
        0
        >>> m.get('banana')
        None
        """
        try:
            return self[key]
        except KeyError:
            return default

