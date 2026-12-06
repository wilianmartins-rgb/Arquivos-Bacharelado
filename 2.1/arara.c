#include <stdio.h>

int main() {
    int araras;
    int gaiolas;

    scanf("%d %d", &araras, &gaiolas);

    int minimo = 5 * araras - 4;
    int passou = gaiolas >= minimo;

    if (passou == 1){printf("S \n");}
    else{printf("N \n");}

    return 0;
}
