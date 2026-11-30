#include<iostream>
#include<vector>
using namespace std;

int fiboDP(int n, vector<int>&f){
    if(n<=1){
        return n;
    }

    if(f[n] != -1){
        return f[n];
    }

    return f[n]= fiboDP(n-1, f) + fiboDP(n-2, f);
}


int main(){
    int n = 6;
    vector<int> f(n+1, -1);
    cout<<fiboDP(n,f)<<endl;
    return 0;
}