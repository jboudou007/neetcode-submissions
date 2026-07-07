class Solution {
public:
    bool hasDuplicate(vector<int>& nums)
    {
        sort(nums.begin(), nums.end()); // Sort the array
        int slow = 0, fast = 1;
        while (fast < nums.size()) {
            if (nums[slow] == nums[fast]) {
                return true; // Found a duplicate
            }
            ++slow;
            ++fast;
        }
        return false; // No duplicates found
    }

    
};
