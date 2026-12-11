class Solution {
public:
    // encode string: length + # + string
    // prefix length
    string encode(vector<string>& strs) {
        std::string result = ""; 
        for(auto& current : strs) {
            result += std::to_string(current.length()) + "#" + current; 
        }

        return result; 
    }

    vector<string> decode(string s) {
        std::vector<string> result;
        
        int i = 0; 
        while(i < s.length()) {
            int j = i; 
            while(s[j] != '#') {
                j++; 
            }

            // take the length from the substring
            int length = std::stoi(s.substr(i, j - i)); 

            std::string current_string = s.substr(j + 1, length);

            result.push_back(current_string); 
            i = j + 1 + length; 
        }

        return result; 
    }
};
