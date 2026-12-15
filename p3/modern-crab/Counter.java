import greenfoot.*;

public class Counter extends Actor {
    private final String label;
    private int score = 0;

    public Counter(String label) {
        this.label = label;
        updateImage();
    }

    public void increment() {
        score++;
        updateImage();
    }

    public int getScore() {
        return score;
    }

    private void updateImage() {
        setImage(new GreenfootImage(label + ": " + score, 18, Color.BLACK, new Color(255, 255, 255, 170)));
    }
}