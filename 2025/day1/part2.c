#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>
#include <string.h>

int main()
{
    FILE * fp;
    char * line = NULL;
    size_t len = 0;
    size_t read;

    fp = fopen("example", "r");
    if (fp == NULL)
        exit(EXIT_FAILURE);

    int point = 50;
    int count = 0;
    char copy[5];
    
    int lines_read = 0;
    int times_zero = 0;
    
    while ((read = getline(&line, &len, fp)) != -1) {
        lines_read++;
        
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
            while (num > 0) {
                point++;
                if (point == 100)
                    point = 0;
                if (point == 0)
                    times_zero++;
                
                num--;
            }
        }
        else if (line[0] == 'L') {
            while (num > 0) {
                point--;
                if (point == -1)
                    point = 99;
                if (point == 0)
                    times_zero++;
                
                num--;
            }
        }
        
        if (point == 0)
            count++;
    }

    printf("lines read: %i\n", lines_read);
    printf("landed on 0: %i\n", count);
    printf("passed through 0: %i\n", times_zero);
    fclose(fp);
    if (line)
        free(line);

}
