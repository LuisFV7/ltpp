import greenfoot.*;

public class Lobster extends Actor {
    private final Counter counter;

    public Lobster(Counter counter) {
        this.counter = counter;
    }

    @Override
    public void act() {
        if (getWorld() == null) return; // ya ha sido comida

        move(4);
        if (Greenfoot.getRandomNumber(100) < 10)
            turn(Greenfoot.getRandomNumber(90) - 45);
        if (getX() <= 5 || getX() >= getWorld().getWidth() - 5) turn(180);
        if (getY() <= 5 || getY() >= getWorld().getHeight() - 5) turn(180);

        Worm worm = (Worm) getOneObjectAtOffset(0, 0, Worm.class);
        if (worm != null) {
            counter.increment();
            getWorld().removeObject(worm);
            Greenfoot.playSound("eating.wav");
        }

        Crab crab = (Crab) getOneObjectAtOffset(0, 0, Crab.class);
        if (crab != null) {
            CrabWorld world = (CrabWorld) getWorld();
            world.removeObject(crab);
            try {
                Greenfoot.playSound("lobster_wins.wav"); // sonido personalizado
            } catch (IllegalArgumentException e) {
                // el fichero aún no existe: no se rompe el juego
            }
            world.endGame("¡La langosta se ha comido al cangrejo! Gana la langosta");
        }
    }
}