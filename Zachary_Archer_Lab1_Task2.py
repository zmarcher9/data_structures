def isValidPassword(new_password, previous_password):
    try:
        def count_chars(s):
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            return count
        
        new_count = count_chars(new_password)
        for old_pwd in previous_password[-3:]:
            if count_chars(old_pwd) == new_count:
                return False
        return True
    except:
        return False    


prev = ['abc','def','ghi','jkl','mno']
print(isValidPassword('xyz',prev))
print(isValidPassword('bac',prev))
print(isValidPassword('ihg',prev))