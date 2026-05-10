
//  public class Loop{
//    public static void main(String[] args) {
//      for(int i=1;i<=10;i++) {
//    System.out.println(i);
//    public static void main(String[] args) {
//    Scanner
//  sc = new Scanner(System.in);
//    System.out.println("enter value of a");
//     int value = sc.nextInt();
//     if(value<=50){
//         System.out.println("gjgjcolo");  
//     }else{
//        System.out.println("hjhgdhjdn"); 
//     }
//     sc.close();
//   }
// }
   
//   public static void main(String[] args) {
//     Scanner in = new Scanner(System.in);
//     System.out.println("enter value of a");
//     int value = in.nextInt();

//     while(value<= 50){ 
//         System.out.println(value);
//         break;
//  }
//  in.close();
// } 

// }
 import java.util.Scanner;
 public class Loop{
public static void main(String[] args) {
    Scanner bc = new Scanner(System.in);
    int salary= bc.nextInt();
    if (salary > 20000){
        salary += 2000;
    }else if(salary >25000){
        salary+=1000;
    }else{
        salary+=500;
    }
    System.out.println(salary);
    bc.close();
   }
 }