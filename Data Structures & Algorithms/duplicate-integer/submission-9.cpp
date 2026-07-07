class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {

        std::unordered_set<int> seen; //hashset to track elements

        for(int num : nums)
        {
            //if the numberin the set, return true(duplicate found)
            if (seen.find(num) != seen.end())
            {
                return true;
            }

            //Otherwise, insert the number
            seen.insert(num);

        }

        return false;

    }
};
