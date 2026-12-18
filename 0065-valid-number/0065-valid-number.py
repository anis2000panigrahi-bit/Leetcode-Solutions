class Solution(object):
    def isNumber(self, s):
        s = s.strip()

        if not s:
            return False

        try:
            float(s)
            return s.lower() not in ("inf", "+inf", "-inf", "infinity", "+infinity", "-infinity", "nan", "+nan", "-nan")
        except ValueError:
            return False