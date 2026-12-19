// RoboBin Uno + L9110S. Integrated LIVE30 edition, not standalone drive.
// Verify wheel directions on a stand before opting into motor output.
const bool ENABLE_WHEELS=false;
const byte motorPins[4][2]={{2,3},{4,5},{6,7},{8,9}};
const bool reversed[4]={true,false,true,false};
const byte trigPin=10, echoPin=11, buttonPin=12;
const int motorSpeed=50, stopDistance=30, resumeDistance=35;
const unsigned long buttonStopTime=10000, sensorInterval=70, lease=450;
unsigned long lastDrive,buttonStart,lastSensorRead;
bool drive=false, paused=false, blocked=true, pressed=false;
byte clearCount=0;

void wheels(bool run){
  for(byte i=0;i<4;i++){
    byte first=motorPins[i][0], second=motorPins[i][1];
    if(!run){
      digitalWrite(first,LOW);
      digitalWrite(second,LOW);
      continue;
    }
    bool firstIsPWM=i==2;
    byte pwmPin=firstIsPWM?first:second;
    byte other=firstIsPWM?second:first;
    bool pwmHigh=(!reversed[i])==firstIsPWM;
    int pwm=map(motorSpeed,0,100,0,255);
    digitalWrite(other,pwmHigh?LOW:HIGH);
    analogWrite(pwmPin,pwmHigh?pwm:255-pwm);
  }
}

void setup(){
  for(byte i=0;i<4;i++)
    for(byte j=0;j<2;j++) pinMode(motorPins[i][j],OUTPUT);
  wheels(false);
  pinMode(buttonPin,INPUT_PULLUP);
  pinMode(trigPin,OUTPUT);
  digitalWrite(trigPin,LOW);
  pinMode(echoPin,INPUT);
  Serial.begin(115200);
}

void checkButton(){
  bool down=digitalRead(buttonPin)==LOW;
  if(down && !pressed){
    paused=true;
    buttonStart=millis();
    drive=false;
    wheels(false);
  }
  pressed=down;
}

void loop(){
  checkButton();
  if(millis()-lastSensorRead>=sensorInterval){
    lastSensorRead=millis();
    digitalWrite(trigPin,HIGH);
    delayMicroseconds(10);
    digitalWrite(trigPin,LOW);
    float cm=pulseIn(echoPin,HIGH,25000UL)/58.0;
    if(cm<=stopDistance || cm>400){
      blocked=true;
      clearCount=0;
    }else if(cm>=resumeDistance){
      if(clearCount<3)clearCount++;
      if(clearCount==3)blocked=false;
    }else clearCount=0;
  }
  checkButton();
  unsigned long now=millis();
  int c=Serial.read();
  if(c=='P'){paused=true;buttonStart=now;}
  if(paused && !pressed && now-buttonStart>=buttonStopTime)paused=false;
  if(c=='D'){drive=true;lastDrive=now;}
  else if(c>=0)drive=false;
  if(paused || blocked || !ENABLE_WHEELS || now-lastDrive>=lease)drive=false;
  wheels(drive);
  if(c=='V')Serial.println(F("LIVE30"));
  else if(c>=0){
    if(paused)Serial.println(F("BUTTON"));
    else if(blocked)Serial.println(F("BLOCKED"));
    else if(drive)Serial.println(F("DRIVE"));
    else if(c=='D' && !ENABLE_WHEELS)Serial.println(F("DISABLED"));
    else Serial.println(F("HOLD"));
  }
}
