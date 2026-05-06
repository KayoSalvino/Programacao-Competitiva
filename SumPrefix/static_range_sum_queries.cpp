#include <bits/stdc++.h>
using namespace std;

#define ll long long
int main(){
    ll qtdValues, qtdQueries;
    cin >> qtdValues >> qtdQueries;

    vector<ll> vetorValores(qtdValues+1), sumPrefix(qtdValues+1,0);

    for(int i = 1; i <= qtdValues;i++){
        cin >> vetorValores[i];
    }

    for(int i = 1; i <= qtdValues;i++){
        sumPrefix[i] = sumPrefix[i-1] + vetorValores[i];
    }

    for(int j = 0; j < qtdQueries;j++){
        ll a,b;
        cin >> a >> b;
        cout << sumPrefix[b] - sumPrefix[a-1] << "\n";
    }

    return 0;
}