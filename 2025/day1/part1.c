#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>
#include <string.h>

int main()
{
    FILE	*fp;
    char	*line = NULL;
    size_t	len = 0;
    size_t	read;

    fp = fopen("example", "r");
    if (fp == NULL)
        exit(EXIT_FAILURE);

    int pass = 50;
    int count = 0;
    char copy[5];
    
    int amt = 0;
    
    while ((read = getline(&line, &len, fp)) != -1) {
        amt++;

        size_t numlen = 0;
        int i = 1;
        while(isdigit(line[i])) {
            numlen++;
            i++;
        }
        
        int num;
        strncpy(copy, line + 1, numlen);
        copy[numlen] = '\0';
        num = atoi(copy);
        
        if (line[0] == 'R') {
            pass = ((pass + num) % 100);
        }
        else if (line[0] == 'L') {
            pass = (((pass - num) % 100) + 100) % 100;
        }
        
        if (pass == 0)
            count++;
    }

    printf("lines read: %i\n", amt);
    printf("count: %i\n", count);
    fclose(fp);
    if (line)
        free(line);

}
