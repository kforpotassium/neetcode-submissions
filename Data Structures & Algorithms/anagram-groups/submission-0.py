class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_set=set()
        word_dict={}
        for i in range(len(strs)):
            word=''.join(sorted(strs[i]))
            if word not in strs_set:
                strs_set.add(word)
                word_dict[word]=[strs[i]]
            else:
                word_dict[word].append(strs[i])
        return list(word_dict.values())
                