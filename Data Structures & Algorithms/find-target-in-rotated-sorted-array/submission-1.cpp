class Solution {
public:
    int search(vector<int>& nums, int target) {
        
        int low = 0;
        int high = nums.size() - 1;

        while(low <= high) {
            int mid = (low + high) / 2;

            if(nums[mid] == target) {
                return mid;
            }

            //left side 
            if(nums[low] <= nums[mid]) {
                if(target < nums[low] || target > nums[mid]) { //target < nums[l] for flipping to the other side
                    low = mid + 1; 
                } else {
                    high = mid - 1;
                } 
            } else { //we are on the right side
                if(target < nums[mid] || target > nums[high]) { //the need to flip
                    high = mid - 1;
                } else {
                    low = mid + 1; 
                }
            }
        }

        return -1; 
    }
};
