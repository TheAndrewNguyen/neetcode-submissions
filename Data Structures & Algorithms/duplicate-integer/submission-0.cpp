class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        std::unordered_set<int> aux; 
        for(auto num : nums){
            if(aux.find(num) == aux.end()){
                aux.insert(num); 
            } else {
                return true; 
            }
        }

        return false; 
    }
};
