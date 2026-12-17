# ROS2 - İki Kaplumbağa Launch Dosyası

## 1. Projenin Amacı

Bu projede ROS2 kullanılarak iki ayrı Turtlesim simülatörünün tek bir launch dosyası ile başlatılması sağlanmıştır. Kaplumbağalar farklı namespace ve hız parametreleriyle daire şeklinde hareket etmektedir.

## 2. Kullanılan Teknolojiler

- Ubuntu 22.04
- ROS2 Humble
- Python
- Turtlesim
- rclpy
- geometry_msgs
- launch
- launch_ros
- YAML
- rqt_graph

## 3. ROS2 Paketinin Oluşturulması

```bash
cd ~/ros2_ws/src
ros2 pkg create launch_py --build-type ament_python --dependencies rclpy geometry_msgs turtlesim launch launch_ros ament_index_python
```

![Klasör yapısı](ekran_goruntuleri/01_klasor_yapisi.png)

**Şekil 1.** ROS2 paketinin dosya ve klasör yapısı.

## 4. Projenin Çalışma Mantığı

`iki_kaplumbaga.launch.py` dosyasında iki Turtlesim simülatörü `kt1` ve `kt2` namespace'leri ile başlatılmıştır.

Her namespace içerisinde bir `daire_param` düğümü çalışmaktadır. Bu düğümler `Twist` mesajı kullanarak kaplumbağaların doğrusal ve açısal hızlarını belirlemektedir.

Kaplumbağaların birbirinden bağımsız hareket etmesi için aşağıdaki konular kullanılmaktadır:

- `/kt1/turtle1/cmd_vel`
- `/kt2/turtle1/cmd_vel`

## 5. Paketin Derlenmesi

```bash
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select launch_py
source install/setup.bash
```

![Derleme](ekran_goruntuleri/02_derleme.png)

**Şekil 2.** ROS2 paketinin başarıyla derlenmesi.

## 6. Launch Dosyasının Çalıştırılması

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

![İki kaplumbağa](ekran_goruntuleri/03_iki_kaplumbaga.png)

**Şekil 3.** İki kaplumbağanın farklı parametrelerle daire çizmesi.

## 7. ROS2 Düğüm Bağlantıları

Düğümleri ve konuları kontrol etmek için aşağıdaki komutlar kullanılmıştır.

```bash
ros2 node list
ros2 topic list
rqt_graph
```

![ROS2 düğüm bağlantıları](ekran_goruntuleri/04_rqt_graph.png)

**Şekil 4.** kt1 ve kt2 namespace'lerindeki ROS2 düğümlerinin haberleşmesi.

## 8. YAML Parametre Dosyası (Bonus)

Kaplumbağaların doğrusal ve açısal hızları `config/parametreler.yaml` dosyasında tanımlanmıştır.

| Namespace | Doğrusal hız | Açısal hız |
| --- | --- | --- |
| kt1 | 1.0 | 1.0 |
| kt2 | 2.0 | 0.8 |

```bash
ros2 param get /kt1/daire_param hiz
ros2 param get /kt1/daire_param acisal_hiz
ros2 param get /kt2/daire_param hiz
ros2 param get /kt2/daire_param acisal_hiz
```

![YAML parametreleri](ekran_goruntuleri/05_yaml_parametreleri.png)

**Şekil 5.** YAML dosyasındaki parametrelerin iki hareket düğümüne aktarılması.

## 9. Launch Argümanları ile Hızların Değiştirilmesi

`hiz1` ve `hiz2` argümanları kullanılarak kaplumbağaların hızları komut satırından değiştirilebilmektedir.

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=1.2
```

```bash
ros2 param get /kt1/daire_param hiz
ros2 param get /kt2/daire_param hiz
```

![Hız argümanları](ekran_goruntuleri/06_hiz_argumanlari.png)

**Şekil 6.** Kaplumbağaların hızlarının launch argümanları ile değiştirilmesi.

## 10. Sonuç

Bu projede iki Turtlesim simülatörü tek bir launch dosyası ile başlatılmıştır. Namespace kullanılarak kaplumbağaların bağımsız hareket etmesi sağlanmıştır. Launch argümanları ve YAML parametre dosyası kullanılarak farklı hız değerleri ile çalışma gerçekleştirilmiştir.