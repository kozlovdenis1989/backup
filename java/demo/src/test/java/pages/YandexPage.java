package pages; // Указываем «прописку» файла (в какой папке он лежит)

import org.openqa.selenium.By; // Импорт для работы с локаторами
import org.openqa.selenium.WebDriver; // Импорт для управления браузером

public class YandexPage { // Объявляем класс страницы
    WebDriver driver; // Переменная, где будет храниться «пульт» от браузера

    // Это КОНСТРУКТОР (аналог __init__ в Python). Срабатывает при создании объекта страницы.
    public YandexPage(WebDriver driver) { 
        this.driver = driver; // Записываем драйвер из теста в переменную этого класса (this = self)
    }

    // Локаторы элементов (в Python ты бы писал просто строки, тут тип By)
    private By searchField = By.name("text"); // Находим поле поиска по атрибуту name="text"

    // Метод для совершения действия на странице (поиск)
    public void searchFor(String text) { 
        driver.findElement(searchField).sendKeys(text); // Находим поле и вводим в него текст
        driver.findElement(searchField).submit(); // Нажимаем Enter (отправляем форму)
    }
}
