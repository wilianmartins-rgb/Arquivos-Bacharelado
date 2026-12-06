#include <stdio.h>

int main() {
    char symbol = '@';
    int idade = 12;
    double pi = 3.1415967;
    float height = 1.75;
    double adult = 7.098;

    printf("The symbol is: %c \n", symbol);

    printf("The age's person is %d years old.\n", idade);

    printf("The pi's number is nearby %.5f \n", pi);

    printf("Your height is %.2f m", height);

    printf("Is the user an adult?: %.3f \n", adult);

    for (int i = 1; i <= 100; i++) {
        printf("%d\n", i);
    }

    return 0;

}
