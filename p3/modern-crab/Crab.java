import greenfoot.*;

public class Crab extends Actor {
    private static final int BONUS_SECONDS = 10;
    private final Counter counter;

    public Crab(Counter counter) {
        this.counter = counter;
    }

    @Override
    public void act() {
        if (getWorld() == null) return; // ya ha sido comido
        move(4);
        if (Greenfoot.isKeyDown("left")) turn(-3);
        if (Greenfoot.isKeyDown("right")) turn(3);
        if (isAtEdge()) turn(17);

        Worm worm = (Worm) getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            CrabWorld world = (CrabWorld) getWorld();
            counter.increment();
            if (worm.isSpecial()) world.addTime(BONUS_SECONDS);
            world.removeObject(worm);
            Greenfoot.playSound("eating.wav");
        }
    }
}