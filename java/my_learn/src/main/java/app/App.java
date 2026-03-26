package app;

import helpers.InputHelper;



public class App {
    public static void main(String args[]){
        
        try {
            var res = InputHelper.get_int("Введите целое чмло");
            // %.2f — теперь всё верно, это для float/double
            for (int i = 3; i != 0; i--){
                res++;

            }
            System.out.printf("Result %d", res); 

        } catch (Exception e) { 
            // Вот здесь мы ловим ошибку, если она случится
            System.out.println("Произошла ошибка в тесте: " + e.getMessage());

        } finally {
            // Это выполнится в любом случае (и при успехе, и при ошибке)
            InputHelper.sc.close();
        }
    }
}
        

        
        
   
