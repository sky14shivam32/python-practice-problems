
#include<stdio.h>
#include<stdlib.h>

struct stu {
    int info;
    struct stu *next;
};

// Function declarations with correct pointer return type
struct stu* create_node(int data);
void addnode_fifo();
void remove_dup();
void traverse();

// Your global pointers
struct stu *p, *temp, *r, *s, *head = NULL;

int main(){
    int a, ch = 1;
    while(ch != 0){
        printf("enter the number:");
        scanf("%d", &a);
        p = create_node(a);
        addnode_fifo();
        printf("\n enter number 1 for continue and 0 for stop:");
        scanf("%d", &ch);
    }
    
    printf("\n the linked list as follows:");
    traverse();
    
    // Calling remove_dup in your style
    printf("\n\n after removing duplicates:");
    remove_dup();
    
    return 0;
}

struct stu* create_node(int a){
    p = ((struct stu*)malloc(sizeof(struct stu)));
    p->info = a;
    p->next = NULL;
    return p;
}

void addnode_fifo(){
    if(head == NULL){
        head = p;
        return;
    }else{
        temp = head;
        while(temp->next != NULL){
            temp = temp->next;
        }
        temp->next = p;
    }
}

void traverse(){
    temp = head;
    while(temp != NULL){
        printf("\n %d", temp->info);
        temp = temp->next;
    }
}

void remove_dup(){
    temp = head;
    while(temp != NULL){
        s = temp;
        r = temp->next;
        while(r != NULL){
            if(r->info == temp->info){
                s->next = r->next;
                free(r);
                r = s->next; 
            } else {
                s = r;
                r = r->next;
            }
        }
        temp = temp->next;
    }
    traverse();
}