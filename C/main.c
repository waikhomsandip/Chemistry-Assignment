#include <stdio.h>

int main(){
    
    // This is a comment 
    /* 
    This one 
    is 
    a 
    multi line 
    comment
    */
//DONT FORGET SEMI COLONS!

    printf("I love you \n");  // \n is for next line 
    printf("Will you be......\nMy gf?\n");  // can be added anywhere

    // when creating - variable data type is defined first followed by its name and value
    int num=10;     // integer --> %d (decimal 1.11-->1)
    float point = 0.1;  // float --> %f --> with decimal points (0.1 --> 0.1)
    double lon = 9.93770238; // double --> %lf & %0.1lf ; 0.1 --> how many? (!5-16 digits)
    char name = "L"; //character --> %C (single character)


    printf("My gf is a %d on %d",num, num );
    printf("Not even %f can be deducted that's why %lf even looks less. \n Her name starts with the letter %c.", point, lon, name);

    return 0;    
}

