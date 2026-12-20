'''
You are given a string s consisting of lowercase English letters ('a' to 'z').

Your task is to:

Find the vowel (one of 'a', 'e', 'i', 'o', or 'u') with the maximum frequency.
Find the consonant (all other letters excluding vowels) with the maximum frequency.
Return the sum of the two frequencies.

Note: If multiple vowels or consonants have the same maximum frequency, you may choose any one of them. If there are no vowels or no consonants in the string, consider their frequency as 0.

The frequency of a letter x is the number of times it occurs in the string.
 

Example 1:

Input: s = "successes"

Output: 6

Explanation:

The vowels are: 'u' (frequency 1), 'e' (frequency 2). The maximum frequency is 2.
The consonants are: 's' (frequency 4), 'c' (frequency 2). The maximum frequency is 4.
The output is 2 + 4 = 6.
Example 2:

Input: s = "aeiaeia"

Output: 3

Explanation:

The vowels are: 'a' (frequency 3), 'e' ( frequency 2), 'i' (frequency 2). The maximum frequency is 3.
There are no consonants in s. Hence, maximum consonant frequency = 0.
The output is 3 + 0 = 3.
 

Constraints:

1 <= s.length <= 100
s consists of lowercase English letters only.
'''

class Solution:
    def maxFreqSum(self, s: str) -> int:
        a = 0
        e = 0
        ii = 0
        o = 0
        u = 0
        
        maxfrqvowels = 0
        for i in range(len(s)):
            if s[i]=="a":
                a += 1

            elif s[i] == "e":
                e += 1

            elif s[i] == "i":
                ii += 1

            elif s[i] == "o":
                o += 1

            elif s[i] == "u":
                u += 1

            maxfrqvowels = max(maxfrqvowels,a,e,ii,o,u)

        maxcon = 0
        b,c,d,f,g,h,j,k,l,m,n,p,q,r,ss,t,v,w,x,y,z = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
        for i in range(len(s)):
            if s[i] == "b":
                b += 1

            elif s[i] == "c":
                c += 1

            elif s[i] =="d":
                d += 1

            elif s[i] =="f":
                f += 1

            elif s[i] =="g":
                g += 1

            elif s[i] == "h":
                h += 1

            elif s[i] == "j":
                j += 1
                
            elif s[i] == "k":
                k += 1

            elif s[i] == "l":
                l += 1

            elif s[i] == "m":
                m += 1

            elif s[i] == "n":
                n += 1

            elif s[i] == "p":
                p += 1

            elif s[i] == "q":
                q += 1

            elif s[i] == "r":
                r += 1

            elif s[i] == "s":
                ss += 1

            elif s[i] == "t":
                t += 1

            elif s[i] == "v":
                v += 1

            elif s[i] == "w":
                w += 1

            elif s[i] =="x":
                x += 1

            elif s[i] == "y":
                y += 1

            elif s[i] == "z":
                z += 1


        
            maxcon = max(maxcon,b,c,d,f,g,h,j,k,l,m,n,p,q,r,ss,t,v,w,x,y,z)

        return maxcon + maxfrqvowels

s = "successes"
object = Solution()
print(object.maxFreqSum(s)) 


'''
Time Complexity:O(n)
Space Complexity:O(1)

'''