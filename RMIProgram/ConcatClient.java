import java.rmi.Naming;
import java.util.Scanner;

public class ConcatClient
{
    public static void main(String args[])
    {
        try
        {
            // Lookup remote object
            ConcatService service =
            (ConcatService) Naming.lookup("rmi://localhost/ConcatService");

            Scanner sc = new Scanner(System.in);

            while(true)
            {
                System.out.println("\nMENU");
                System.out.println("1. Concatenate Strings");
                System.out.println("2. Exit");

                System.out.print("Enter choice: ");
                int choice = sc.nextInt();
                sc.nextLine();

                if(choice == 1)
                {
                    System.out.print("Enter first string: ");
                    String str1 = sc.nextLine();

                    System.out.print("Enter second string: ");
                    String str2 = sc.nextLine();

                    String result = service.concatenate(str1, str2);

                    System.out.println("Concatenated String: " + result);
                }
                else if(choice == 2)
                {
                    System.out.println("Exiting...");
                    break;
                }
                else
                {
                    System.out.println("Invalid choice");
                }
            }

            sc.close();
        }
        catch(Exception e)
        {
            System.out.println("Client Error: " + e);
        }
    }
}
