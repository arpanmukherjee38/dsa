#include<iostream>
#include<map>
#include<unordered_map>
using namespace std;

int main(){
    //Creation
    unordered_map<string,int>p;

    //Insertion
    //1
    pair<string, int>m = make_pair("turn",1);
    p.insert(m);
    //2
    pair<string,int>pair2("burn",2);
    p.insert(pair2);
    //3
    p["arpan"] = 4;

    //searching
    cout<< p["arpan"]<<endl;
    cout<< p.at("turn") <<endl;
    //cout<<p.at("random")<<endl; -> error
    //but when you try with this
    cout<<p["random"]<<endl; // o/p-> 0


    //size
    cout<<p.size()<<endl;

    //check the value is present or not
    cout<<p.count("love")<<endl; // o/p will be in 0 or 1 formet

    //erase
    cout<<p.erase("love")<<endl;
    cout<<p.size()<<endl;


    //iterator
    unordered_map<string,int> :: iterator it = p.begin();

    while(it != p.end()){
        cout<< it->first << " "<< it->second <<endl;
        it++; 
    }
    return 0;
}