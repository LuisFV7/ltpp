import greenfoot.*;

public class Worm extends Actor {
    private static final int SPEED = 1; // los jugadores se mueven a 3-4
    private boolean special;
    private int direction = (Greenfoot.getRandomNumber(2) == 0) ? 1 : -1;

    public Worm() {
        this(false);
    }

    public Worm(boolean special) {
        this.special = special;
        if (special) {
            GreenfootImage img = new GreenfootImage(getImage());
            img.setColor(Color.YELLOW);
            img.drawOval(0, 0, img.getWidth() - 1, img.getHeight() - 1);
            setImage(img);
        }
    }

    @Override
    public void act() {
        if (getWorld() == null) return;
        setLocation(getX() + direction * SPEED, getY()); // solo horizontal
        if (isAtEdge()) direction = -direction;          // rebota en el margen
        if (special && Greenfoot.getRandomNumber(100) < 25) turn(15);
    }

    public boolean isSpecial() {
        return special;
    }
}