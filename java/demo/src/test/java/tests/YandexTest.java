package tests; // Этот файл лежит в папке tests

import org.openqa.selenium.WebDriver; // Импорт базы Selenium
import org.openqa.selenium.chrome.ChromeDriver; // Импорт драйвера Хрома
import pages.YandexPage; // Импортируем нашу страницу из соседней папки

public class YandexTest { // Главный класс нашего теста
    public static void main(String[] args) { // Точка входа, откуда Java начнет читать код
        
        // Создаем объект драйвера (открывается пустое окно браузера)
        WebDriver driver = new ChromeDriver(); 

        try { // Блок «попробуй выполнить» (как в Python), чтобы в случае ошибки закрыть браузер
            
            // Создаем экземпляр нашей страницы и отдаем ей драйвер (связываем их)
            YandexPage yaPage = new YandexPage(driver); 

            driver.get("https://ya.ru"); // Переходим на сайт
            
            // Вызываем метод нашей страницы (бизнес-логика)
            yaPage.searchFor("Bell Integrator"); 

            // Печатаем заголовок новой страницы, чтобы убедиться, что поиск сработал
            System.out.println("Текущий заголовок: " + driver.getTitle());

        } catch (Exception e) { // Если что-то упало (например, не нашли элемент)
            System.out.println("Ой, тест упал: " + e.getMessage()); // Печатаем причину
        } finally { // Этот блок выполнится ВСЕГДА (как в Python), даже если тест упал
            driver.quit(); // Закрываем браузер и завершаем процесс
        }
    }
}
