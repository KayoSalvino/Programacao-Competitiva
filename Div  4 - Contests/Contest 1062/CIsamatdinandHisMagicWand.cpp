#include <iostream>
#include <algorithm>
#include <vector>
using namespace std; 

void fastIO(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
}
int main(){
    fastIO();

    int numTests; cin >> numTests;
    for(int i = 0; i < numTests; i++){
        int numToys;
        cin >> numToys;
        vector<long long> valueToy(numToys);

        bool temPar = false;
        bool temImpar = false;
        for(int j = 0; j < numToys; j++){
           
            cin >> valueToy[j];

            if(valueToy[j] % 2 == 0){
                temPar = true;
            }else{
                temImpar = true;
            }
        }

        if(temPar && temImpar){
            sort(valueToy.begin() , valueToy.end());
        }

        for(int j = 0; j < numToys;j++){
            cout << valueToy[j] << " ";
        }

        cout << "\n";
        }

        return 0;
    }
