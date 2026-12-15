import greenfoot.*;

public class CrabWorld extends World {
    private static final int NUM_WORMS = 15;
    private static final int SPECIAL_PROBABILITY = 20;
    private static final int INITIAL_SECONDS = 30;
    private static final int ACTS_PER_SECOND = 60;

    private final Counter crabCounter = new Counter("Cangrejo");
    private final Counter lobsterCounter = new Counter("Langosta");
    private final Counter whaleCounter = new Counter("Ballena");
    private int remainingActs;
    private boolean gameOver = false;

    public CrabWorld() {
        super(560, 560, 1);
        remainingActs = INITIAL_SECONDS * ACTS_PER_SECOND;
        setPaintOrder(Counter.class); // los contadores se dibujan encima
        prepare();
    }

    private void prepare() {
        addObject(crabCounter, 80, 50);
        addObject(lobsterCounter, 80, 75);
        addObject(whaleCounter, 80, 100);

        // Los 3 jugadores se crean al empezar
        addObject(new Crab(crabCounter), getWidth() / 2, getHeight() / 2);
        addObject(new Lobster(lobsterCounter), getWidth() - 60, 60);
        addObject(new Whale(whaleCounter), 60, getHeight() - 60);

        for (int i = 0; i < NUM_WORMS; i++) {
            boolean special = Greenfoot.getRandomNumber(100) < SPECIAL_PROBABILITY;
            addObject(new Worm(special),
                      Greenfoot.getRandomNumber(getWidth()),
                      Greenfoot.getRandomNumber(getHeight()));
        }
        showText("Tiempo: " + INITIAL_SECONDS, 60, 20);
    }

    @Override
    public void act() {
        if (gameOver) return;
        remainingActs--;
        showText("Tiempo: " + getSecondsLeft(), 60, 20);

        if (getObjects(Worm.class).isEmpty()) {
            endGame("¡No quedan gusanos! Gana " + getWinnerByWorms());
        } else if (remainingActs <= 0) {
            endGame("¡Se acabó el tiempo! Pierde el cangrejo");
        }
    }

    public void endGame(String message) {
        if (gameOver) return;
        gameOver = true;
        showText(message, getWidth() / 2, getHeight() / 2);
        Greenfoot.stop();
    }

    private String getWinnerByWorms() {
        int c = crabCounter.getScore();
        int l = lobsterCounter.getScore();
        int w = whaleCounter.getScore();
        int max = Math.max(c, Math.max(l, w));
        int leaders = (c == max ? 1 : 0) + (l == max ? 1 : 0) + (w == max ? 1 : 0);
        if (leaders > 1) return "nadie (empate)";
        if (c == max) return "el cangrejo";
        if (l == max) return "la langosta";
        return "la ballena";
    }

    public void addTime(int seconds) {
        remainingActs += seconds * ACTS_PER_SECOND;
    }

    public int getSecondsLeft() {
        return (remainingActs + ACTS_PER_SECOND - 1) / ACTS_PER_SECOND;
    }
}