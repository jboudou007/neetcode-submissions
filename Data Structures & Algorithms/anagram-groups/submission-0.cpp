class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs)
    {

        unordered_map<string, vector<string>> anaGroups;

        // Iterate over each string in the input
        for (string s : strs)
        {
            string sortedStr = s; // Copy the original string
            sort(sortedStr.begin(), sortedStr.end()); // Sort the string
            anaGroups[sortedStr].push_back(s); // Add the original string to the corresponding group
        
        }

        // Prepare the result by extracting the grouped anagrams
        vector<vector<string>> result;
        for (auto& group : anaGroups) {
            result.push_back(group.second);
        }

        return result;
        
    }
};
