de<stdlib.h>
struct stu* create_Node(int data);
void addnode();
void traverse();
void del_userwant(int target);
struct stu{
    int info;
    struct stu* next;
    
} *temp,*p, *r,*head=NULL;
int main(){#include<stdio.h>
#inclu
int a,ch=1,item;
    while(ch != 0){
        printf("\n enter the number:");
            scanf("%d",&a);
        p=create_Node(a);
        addnode();
        printf("\n enter 0 for stop and 1 for continue:");
        scanf("%d",&ch);
        
    }
    traverse();

    

    printf("\n enter the number which you want to delete:");
    scanf("%d",&item);
    del_userwant(item);

    
    
    printf("\n the deleted list as fallows");
    traverse();
    return 0;
}
struct stu* create_Node(int a){
    p=((struct stu*) malloc (sizeof(struct stu)));
    p->info=a;
    p->next=NULL;
    return p;
}
void addnode(){
    temp=head;
    if(head==NULL){
        head=p;
        return;
    }
    else{
        while(temp->next != NULL){
            temp=temp->next;
            
        }
        temp->next=p;
    }
}


    void traverse(){
        temp=head;
        while(temp != NULL){
            printf("\n %d",temp->info);
            temp=temp->next;
        }
    }
void del_userwant(int item){
    if(head==NULL){
        printf("\n nothing have to delete");
    }
    temp=head;
    while(temp->info != item){
        
            
        
        r=temp;
        temp=temp->next;
        
    }
    r->next=temp->next;
    free(temp);
    
    
}