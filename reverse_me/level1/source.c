#include <stdio.h>
#include <string.h>

int main(void)
{
    char secret_key[14] = "__stack_check";
    char input[100];

    printf("Please enter key: ");
    scanf("%s", input);

    if (strcmp(input, secret_key) == 0)
        printf("Good job.\n");
    else
        printf("Nope.\n");

    return 0;
}
