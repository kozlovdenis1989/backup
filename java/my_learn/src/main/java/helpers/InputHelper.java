package helpers;



import java.util.Scanner;

public class InputHelper {
    public static final Scanner sc = new Scanner(System.in);


    private static String get_line(String message){

        System.out.println(message);
        return sc.nextLine().trim();
    }

    public static final int get_int(String message) {

        while (true) { 
            
            try {
                return Integer.parseInt(get_line(message)); 
            } catch (NumberFormatException e) {
                System.out.println("Ошибка!");
            }
        }
    }

    public static final float get_float(String message) {

        while (true) { 
            
            try {
                return Float.parseFloat(get_line(message)); 
            } catch (NumberFormatException e) {
                System.out.println("Ошибка!");
            }
        }
    }
}
