import greenfoot.*;

public class Whale extends Actor {
    private static final int BASE_W = 60;
    private static final int BASE_H = 36;
    private static final int GROWTH = 8;
    private static final int MAX_W = 200;

    private final Counter counter;
    private final GreenfootImage baseImage;
    private int width = BASE_W;

    public Whale(Counter counter) {
        this.counter = counter;
        baseImage = new GreenfootImage(BASE_W, BASE_H);
        baseImage.setColor(new Color(70, 110, 190));
        baseImage.fillOval(0, 4, BASE_W - 14, BASE_H - 8);
        baseImage.fillPolygon(new int[]{BASE_W - 20, BASE_W - 1, BASE_W - 1},
                              new int[]{BASE_H / 2, 2, BASE_H - 3}, 3);
        baseImage.setColor(Color.WHITE);
        baseImage.fillOval(10, 10, 6, 6);
        baseImage.setColor(Color.BLACK);
        baseImage.fillOval(12, 12, 3, 3);
        setImage(baseImage);
    }

    @Override
    public void act() {
        if (getWorld() == null) return; // ya ha sido comida

        move(3);
        if (Greenfoot.isKeyDown("a")) turn(-3);
        if (Greenfoot.isKeyDown("d")) turn(3);
        if (isAtEdge()) turn(17);

        Worm worm = (Worm) getOneIntersectingObject(Worm.class);
        if (worm != null) {
            counter.increment();
            getWorld().removeObject(worm);
            Greenfoot.playSound("eating.wav");
            grow();
        }

        Lobster lobster = (Lobster) getOneIntersectingObject(Lobster.class);
        if (lobster != null) {
            getWorld().removeObject(lobster);
            grow();
        }

        Crab crab = (Crab) getOneIntersectingObject(Crab.class);
        if (crab != null) {
            CrabWorld world = (CrabWorld) getWorld();
            world.removeObject(crab);
            world.endGame("¡La ballena se ha comido al cangrejo! Gana la ballena");
        }
    }

    private void grow() {
        width = Math.min(MAX_W, width + GROWTH);
        GreenfootImage img = new GreenfootImage(baseImage);
        img.scale(width, width * BASE_H / BASE_W);
        setImage(img);
    }
}