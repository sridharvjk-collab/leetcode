class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        lower = False
        upper = False
        digit = False
        for ch in password:
            if ch.islower():
                lower = True
            elif ch.isupper():
                upper = True
            elif ch.isdigit():
                digit = True
        missing_types = 0
        if not lower:
            missing_types += 1
        if not upper:
            missing_types += 1
        if not digit:
            missing_types += 1
        total_replace = 0
        count_mod_0 = 0
        count_mod_1 = 0
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            group_len = j - i
            if group_len >= 3:
                total_replace += group_len // 3
                if group_len % 3 == 0:
                    count_mod_0 += 1
                elif group_len % 3 == 1:
                    count_mod_1 += 1
            i = j
        if n < 6:
            need_to_add = 6 - n
            return max(missing_types, need_to_add)
        if n <= 20:
            return max(missing_types, total_replace)
        need_to_delete = n - 20
        use = min(need_to_delete, count_mod_0)
        total_replace -= use
        need_to_delete -= use
        use = min(need_to_delete // 2, count_mod_1)
        total_replace -= use
        need_to_delete -= use * 2
        total_replace -= need_to_delete // 3
        if total_replace < 0:
            total_replace = 0
        return (n - 20) + max(missing_types, total_replace)