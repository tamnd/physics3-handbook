// E1, Chapter 6, lab:cur-rc-discharge. The discharge of a capacitor through a resistor.
//
// Circuit: pin 7 -> resistor R (10 kOhm) -> positive lead of the capacitor C (100 uF electrolytic).
// The negative lead of the capacitor (the stripe) goes to GND. The positive lead also goes to A0.
//
// Each time the board starts (press reset), the sketch charges the capacitor for 10 s through R, then sets
// pin 7 to 0 V, so that the capacitor discharges through R into the pin. Every 50 ms for 5 s it reads A0 and
// sends one line "t,N" to the serial port at 115200 baud: t is the time in seconds from the start of the
// discharge, and N is the reading from 0 to 1023. The voltage is V = N * 5.00 V / 1023.

const int PIN_OUT = 7;
const int PIN_IN = A0;
const unsigned long CHARGE_MS = 10000;  // about ten time constants for RC = 1 s
const unsigned long STEP_MS = 50;       // the time between readings
const int SAMPLES = 101;                // the readings at 0, 0.05, ..., 5.00 s

void setup() {
  Serial.begin(115200);
  pinMode(PIN_OUT, OUTPUT);

  Serial.println("# charging for 10 s");
  digitalWrite(PIN_OUT, HIGH);
  delay(CHARGE_MS);

  Serial.println("# t_s,N");
  digitalWrite(PIN_OUT, LOW);
  unsigned long t0 = millis();
  for (int k = 0; k < SAMPLES; k++) {
    while (millis() - t0 < k * STEP_MS) {
      // wait for the time of the next reading
    }
    unsigned long t = millis() - t0;
    int n = analogRead(PIN_IN);
    Serial.print(t / 1000.0, 3);
    Serial.print(",");
    Serial.println(n);
  }
  Serial.println("# done: press reset for another run");
}

void loop() {
  // nothing: one run for each reset
}
