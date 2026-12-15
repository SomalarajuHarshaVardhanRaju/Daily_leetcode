class Solution:
    def matchReplacement(self, s, sub, mappings):
        
        # Store allowed replacements
        mapping = {}

        for old, new in mappings:
            if old not in mapping:
                mapping[old] = set()

            mapping[old].add(new)

        n = len(s)
        m = len(sub)

        # Try every possible substring
        for i in range(n - m + 1):

            match = True

            for j in range(m):

                # Characters are already equal
                if s[i + j] == sub[j]:
                    continue

                # Check whether replacement is allowed
                if s[i + j] not in mapping.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
