import java.util.Scanner;
public class Trial {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.println("enter roll no.");
        int rollno = in.nextInt(); 
        System.out.println("your rollno. is: "+ rollno);
        in.close();
    }
}
