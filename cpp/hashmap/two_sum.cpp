#include <iostream>
#include <vector>
#include <list>
#include <unordered_map>
using namespace std;

class SimpleHashMap {
private:
    int capacity;
    int count;
    vector<list<pair<int, int>>> buckets;  // array of chains (key, value)

    int hashFunction(int key) {
        return key % capacity;  // simplified hash for integer keys
    }

    void resize() {
        vector<list<pair<int, int>>> oldBuckets = buckets;
        capacity *= 2;
        buckets.assign(capacity, list<pair<int, int>>());
        count = 0;

        // Re-insert every existing pair into the new, bigger bucket array
        for (auto& bucket : oldBuckets) {
            for (auto& kv : bucket) {
                put(kv.first, kv.second);
            }
        }
    }

public:
    SimpleHashMap(int initialCapacity = 8)
        : capacity(initialCapacity), count(0), buckets(initialCapacity) {}

    void put(int key, int value) {
        int index = hashFunction(key);
        auto& bucket = buckets[index];

        // Check if key already exists -> update it
        for (auto& kv : bucket) {
            if (kv.first == key) {
                kv.second = value;
                return;
            }
        }

        bucket.push_back({key, value});
        count++;

        // Resize if load factor gets too high
        if ((double)count / capacity > 0.75) {
            resize();
        }
    }

    bool get(int key, int& outValue) {
        int index = hashFunction(key);
        for (auto& kv : buckets[index]) {
            if (kv.first == key) {
                outValue = kv.second;
                return true;
            }
        }
        return false;
    }
};

vector<int> twoSum(vector<int>& numbers, int target) {
    unordered_map<int, int> seen;  // number_value -> index where we saw it

    for (int i = 0; i < (int)numbers.size(); i++) {
        int complement = target - numbers[i];
        if (seen.find(complement) != seen.end()) {
            return {seen[complement], i};
        }
        seen[numbers[i]] = i;  // remember this number and its index
    }

    return {};  // no solution found
}

int main() {
    vector<int> nums = {2, 7, 11, 15};
    vector<int> result = twoSum(nums, 9);

    cout << result[0] << " " << result[1] << endl;  // Expect: 0 1

    return 0;
}