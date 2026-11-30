#include<iostream>
#include<vector>
#include<stdexcept>
using namespace std;

class minHeap{
private:
    vector<int>data;

    int parent(int i){
        return (i-1)/2;
    }
    int leftChild(int i){
        return 2*i +1;
    }
    int rightChild(int i){
        return 2*i+2;
    }

    void shiftUp(int index){
        while(index > 0){
            int prentIndex = parent(index);
            if(data[index] < data[prentIndex]){
                swap(data[index], data[prentIndex]);
                index = prentIndex;
            }else{
                break;
            }
        }
    }

    void shiftDown(int index){
        int size = data.size();
        while(true){
            int left = leftChild(index);
            int right = rightChild(index);
            int smallest  = index;

            if (left < size && data[left] < data[smallest]) {
                smallest = left;
            }
            if(right< size && data[right] < data[smallest]){
                smallest = index;
            }
            if(smallest == index){
                break;
            }
            swap(data[index], data[smallest]);
            index = smallest;
        }
    }
public:
    void push(int value){
        data.push_back(value);
        shiftUp(data.size()-1);
    }

    int popMin() {
        if(data.empty()) throw runtime_error("pop from a empty heap");

        int minValue = data[0];
        int lastValue = data.back();
        data.pop_back();


        if(!data.empty()){
            data[0] = lastValue;
            shiftDown(0);
        }
        return minValue;
    }

    int peekMin() {
        if (data.empty()) throw runtime_error("heap is empty");
        return data[0];
    }

    int size() { return data.size(); }
    bool empty() { return data.empty(); }
};


vector<int> findKSmallest(vector<int>& numbers, int k){
    minHeap heap;
    for(int num : numbers){
        heap.push(num);
    }

    vector<int>result;
    for(int i=0;i<k;i++){
        result.push_back(heap.popMin());
    }
    return result;
}

int main() {
    vector<int> nums = {7, 2, 9, 4, 1, 8};
    vector<int> smallest = findKSmallest(nums, 3);

    for (int val : smallest) {
        cout << val << " ";
    }
    cout << endl;  // Expect: 1 2 4

    return 0;
}
