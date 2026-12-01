#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void no(void)
{
    puts("Nope.");
    exit(1);
}

void ok(void)
{
    puts("Good job.");
}

int main(void)
{
    char input[24];
    char decoded[9];
    char temp[4];
    size_t i;
    size_t j;

    printf("Please enter key: ");

    if (scanf("%23s", input) != 1)
        no();

    if (input[1] != '0')
        no();

    if (input[0] != '0')
        no();

    fflush(stdin);

    memset(decoded, 0, 9);
    decoded[0] = 'd';
    temp[3] = '\0';

    i = 2;
    j = 1;

    while (strlen(decoded) < 8 && i < strlen(input))
    {
        temp[0] = input[i];
        temp[1] = input[i + 1];
        temp[2] = input[i + 2];

        decoded[j] = (char)atoi(temp);

        i += 3;
        j++;
    }

    decoded[j] = '\0';

    if (strcmp(decoded, "delabere") == 0)
        ok();
    else
        no();

    return 0;
}
