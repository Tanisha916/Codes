import java.rmi.Naming;
import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;

public class ConcatServer extends UnicastRemoteObject implements ConcatService
{
    // Constructor
    protected ConcatServer() throws RemoteException
    {
        super();
    }

    // Concatenation method
    public String concatenate(String str1, String str2) throws RemoteException
    {
        return str1 + str2;
    }

    // Main method
    public static void main(String args[])
    {
        try
        {
            // Create server object
            ConcatServer server = new ConcatServer();

            // Bind object with name
            Naming.rebind("rmi://localhost/ConcatService", server);

            System.out.println("Server is running...");
        }
        catch(Exception e)
        {
            System.out.println("Server Error: " + e);
        }
    }
}
