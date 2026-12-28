---
title: "Thực hành: một dao động lớn"
source: content/F5-computational-physics/07-hamiltonian-integrators/06-ham-pendulum-lab.md
source_hash: "5fe88f54"
translator: agent
reviewed_by: ""
---

Một con lắc dao động với góc nhỏ có chu kì $2\pi\sqrt{L/g}$, dù góc ấy là bao nhiêu. Một con lắc thả từ góc 90 độ thì không như vậy. Chu kì của nó dài hơn 18 phần trăm, và ngắn dần khi dao động tắt dần. Không công thức nào ở trường phổ thông cho được chu kì này, nhưng phương pháp nhảy cóc thì cho được, với góc bất kì. Bài thực hành này treo một chiếc điện thoại bằng hai sợi dây và thả nó từ góc 90 độ. Con quay hồi chuyển của điện thoại ghi lại dao động, rồi ta so bản ghi với phương pháp nhảy cóc.

::: lab lab:ham-large-swing (Một dao động lớn) {kind=home kit=phone}
*Mục tiêu.* Ghi lại dao động của một chiếc điện thoại treo bằng hai sợi dây và thả từ góc 90 độ. Từ tốc độ quay, tìm chu kì và biên độ của từng dao động. So mỗi chu kì với phương pháp nhảy cóc ở cùng biên độ, và với $2\pi\sqrt{L/g}$.

*Dụng cụ.* Một điện thoại có cài ứng dụng miễn phí phyphox, đặt trong ốp. Hai sợi dây chắc, mỗi sợi dài khoảng 1 m, và băng dính loại khoẻ. Hai cái móc ở cùng độ cao, cách nhau 40 đến 80 cm, chẳng hạn ở hai bên một khung cửa. Một thước dây. Một chiếc gối đệm. Một máy tính để đọc tệp mà phyphox xuất ra.

*Các bước.*

1. Dán thật chặt một đầu của mỗi sợi dây vào một góc trên của ốp điện thoại. Buộc hai đầu còn lại vào hai cái móc, để hai sợi dây tạo thành hình chữ V. Nếu chỉ treo bằng một sợi dây, điện thoại sẽ xoay quanh dây, và con quay hồi chuyển không còn đo đúng góc của dao động. Hình chữ V giữ cho nó không xoay, và điện thoại dao động vuông góc với đường nối hai móc. Chỉnh dây sao cho tâm điện thoại treo thấp hơn đường ấy khoảng 75 cm. Chiều dài $L$ là khoảng cách theo phương thẳng đứng từ đường nối hai móc đến tâm điện thoại: hãy đo nó.
2. Trong phyphox, mở mục "Gyroscope (rotation rate)". Đặt tốc độ ghi là 100 lần đọc mỗi giây nếu ứng dụng cho phép. Tìm xem trục nào của điện thoại nằm dọc theo đường nối hai móc, tức là vuông góc với mặt phẳng dao động. Với điện thoại treo đứng, đó là trục x.
3. Nâng điện thoại ra một bên tới khi cả hai sợi dây căng thẳng và nằm ngang, điện thoại ngang tầm hai móc. Bắt đầu ghi, và giữ yên điện thoại trong một giây.
4. Buông tay mà không đẩy. Để điện thoại dao động trong một phút mà không chạm vào nó, rồi dừng ghi.
5. Xuất bản ghi theo định dạng "CSV (Comma, decimal point)". Làm lại thêm hai lần nữa.
6. Mở cửa sổ dòng lệnh trong thư mục `examples` của cuốn sổ tay. Chạy `SWING_FILE=run1.csv SWING_L=0.75 SWING_COL=1 go test ./F5/verlet -run TestMySwing -v`, thay vào đó đường dẫn tới tệp của bạn và chiều dài bạn đo được, tính bằng mét. `SWING_COL` là số thứ tự cột của trục dao động, đếm từ 0, trong đó cột 0 là thời gian. Trong tệp xuất từ phyphox, trục x nằm ở cột 1. Trên Windows, hãy đặt ba giá trị này bằng lệnh `set` trước. Bài kiểm tra tự tìm thời điểm buông tay và in ra cho lần chạy của bạn một bảng giống @tbl:ham-swing.

::: safety
Dọn trống khoảng không bên dưới, và đặt gối đệm ở dưới điểm thấp nhất. Ở góc 90 độ, điện thoại cách đường nối hai móc 0,75 m, nên cần để trống khoảng 0,75 m ở mỗi bên. Không để người hay đồ vật nằm trong cung dao động. Ở điểm thấp nhất của một dao động thả từ 90 độ, hai sợi dây cùng kéo với lực bằng ba lần trọng lượng của điện thoại. Hãy dùng dây, băng dính và móc chịu được lực lớn hơn thế nhiều. Kiểm tra băng dính và các nút buộc trước mỗi lần chạy.
:::
:::

## Bản ghi

*Số liệu mô phỏng.* Các con số trong mục này là số liệu mô phỏng, không phải phép đo. Chúng lấy từ bộ dữ liệu `phone-pendulum`, được tính từ một mô hình của dao động rồi cộng thêm các sai số của một con quay hồi chuyển. Hãy tự làm thí nghiệm và dùng số liệu của chính bạn.

Mô hình treo điện thoại thấp hơn đường nối hai móc 0,75 m, với $g = 9{,}81$ m/s². Không khí làm chậm dao động qua một số hạng cản $-\gamma\dot\theta$ với $\gamma = 0{,}004$ s⁻¹. Điện thoại được thả từ góc 90 độ lúc $t = 1$ s. Con quay hồi chuyển đọc tốc độ $\dot\theta$ cứ 0,01 s một lần, trong 61 s. Mỗi lần đọc có độ lệch nền 0,003 rad/s và sai số ngẫu nhiên 0,010 rad/s.

@fig:ham-lab (a) cho thấy phần đầu của bản ghi. Trước 1 s, các số đọc dao động quanh độ lệch nền. Sau đó tốc độ quay đổi chiều qua lại, lên tới 5,1 rad/s về mỗi phía khi điện thoại đi qua điểm thấp nhất. Hàm `Swing` trong tệp kiểm tra đọc bản ghi và phân tích nó qua bốn bước. `Example_swing` chạy hàm ấy trên bản ghi này, còn `TestMySwing` chạy trên bản ghi của bạn.

- Số đọc đầu tiên vượt quá 0,5 rad/s đánh dấu lúc buông tay, ở đây là 1,04 s. Các số đọc kết thúc trước đó 0,1 s dao động quanh độ lệch nền. Trung bình của chúng là độ lệch nền, 0,0022 rad/s, và độ phân tán của chúng là nhiễu, 0,0097 rad/s. Độ lệch nền được trừ khỏi mọi số đọc.
- Tại mỗi điểm quay đầu, tốc độ quay đi qua 0. Một đoạn thẳng nối hai số đọc ở hai bên xác định thời điểm đi qua 0. Bản ghi có 59 điểm quay đầu.
- Giữa hai điểm quay đầu, điện thoại quét từ bên này sang bên kia. Quy tắc hình thang của Chương 5 cộng dồn tốc độ quay để cho góc đã quét. Một nửa góc ấy là biên độ của dao động đó.
- Khoảng thời gian từ một điểm quay đầu tới điểm quay đầu thứ hai sau nó là một chu kì. Biên độ của chu kì ấy là trung bình của hai lần quét trong nó.

Với mỗi chu kì, bài kiểm tra cho phương pháp nhảy cóc của @sec:ham-leapfrog chạy từ biên độ đó, ở trạng thái nghỉ. Nó tìm thời điểm đầu tiên góc bằng 0, tức một phần tư chu kì:

```go file=examples/F5/verlet/swing_test.go region=period
```go file=examples/F5/verlet/swing_test.go region=period
// LeapfrogPeriod returns the period of the pendulum p²/2 - cos q released at
// rest from the angle a, in units of 1/omega0. It runs the leapfrog with the
// step h until q first crosses 0, places the crossing by a straight line
// between the two steps, and takes four times that quarter period.
func LeapfrogPeriod(a, h float64) float64 {
    q, p := []float64{a}, []float64{0}
    t := 0.0
    for {
        q0 := q[0]
        Leapfrog(Pendulum, q, p, h)
        if q[0] <= 0 {
            return 4 * (t + h*q0/(q0-q[0]))
        }
        t += h
    }
}

// ExactPeriod returns the same period from the arithmetic-geometric mean:
// 2 pi / AGM(1, cos(a/2)).
func ExactPeriod(a float64) float64 {
    x, y := 1.0, math.Cos(a/2)
    for math.Abs(x-y) > 1e-15 {
        x, y = (x+y)/2, math.Sqrt(x*y)
    }
    return 2 * math.Pi / x
}
```
```

Con lắc ở đây có $\omega_0 = 1$. Muốn có chu kì tính bằng giây, ta chia kết quả cho $\omega_0 = \sqrt{g/L} = 3{,}617$ s⁻¹. Bước $h = 0{,}001$ là ngắn: theo @sec:ham-leapfrog, khi đó phương pháp nhảy cóc chạy nhanh hơn khoảng $h^2/24 = 4 \times 10^{-8}$ chu kì. Hàm thứ hai cho chu kì chính xác của con lắc bằng trung bình cộng nhân của Gauss. Đó là một phép đối chiếu, phương pháp nhảy cóc không cần đến nó.

## Chu kì theo biên độ

| chu kì | bắt đầu (s) | biên độ (độ) | đo được (s) | nhảy cóc (s) |
| --- | --- | --- | --- | --- |
| 1 | 2,025 | 89,55 | 2,0481 | 2,0470 |
| 6 | 12,227 | 87,50 | 2,0305 | 2,0306 |
| 11 | 22,349 | 85,48 | 2,0135 | 2,0152 |
| 16 | 32,394 | 83,54 | 2,0020 | 2,0009 |
| 21 | 42,373 | 81,69 | 1,9878 | 1,9878 |
| 26 | 52,286 | 79,85 | 1,9760 | 1,9751 |

: Cứ năm chu kì lấy một trong bản ghi mô phỏng của `phone-pendulum`, từ `Example_swing`. Chu kì của phương pháp nhảy cóc được tính ở biên độ đo được; chu kì chính xác tính bằng trung bình cộng nhân trùng với nó ở mọi chữ số trong bảng. {#tbl:ham-swing}

Dao động tắt dần từ 89,55 xuống 79,85 độ trong 50 s. Cũng trong thời gian đó, chu kì giảm từ 2,048 xuống 1,976 s. Chu kì của dao động nhỏ là $2\pi\sqrt{L/g} = 1{,}7373$ s. Ở 89,55 độ, chu kì đo được dài gấp 1,18 lần. Vậy ở đây công thức cho dao động nhỏ sai 18 phần trăm, và ngay cả ở 80 độ vẫn sai 14 phần trăm.

Phương pháp nhảy cóc bám theo các chu kì đo được. Trên cả 29 chu kì, hiệu giữa chu kì đo được và chu kì của phương pháp nhảy cóc có trung bình 0,04 ms và độ lệch chuẩn 0,82 ms. Độ phân tán ấy có phải là nhiễu của các số đọc không? Gần một điểm quay đầu, tốc độ quay thay đổi khoảng 0,13 rad/s giữa hai lần đọc. Khi đó một sai số đọc 0,0097 rad/s làm thời điểm đi qua 0 xê dịch khoảng 0,6 ms. Một chu kì là hiệu của hai thời điểm như thế, nên sai số của nó vào cỡ $\sqrt2 \times 0{,}6 = 0{,}85$ ms, gần với 0,82 ms tìm được. 29 chu kì nối tiếp nhau, nên mỗi điểm quay đầu ở giữa bản ghi vừa kết thúc một chu kì vừa mở đầu chu kì sau. Sai số của nó triệt tiêu khi cộng các chu kì lại, vì tổng ấy chỉ là thời điểm đi qua 0 cuối cùng trừ thời điểm đầu tiên. Do đó trung bình của các chu kì đo được có sai số $0{,}85/29 = 0{,}03$ ms. Quy tắc $s/\sqrt{N}$ dành cho các sai số độc lập sẽ cho 0,15 ms, lớn gấp năm lần. Các chu kì của phương pháp nhảy cóc góp thêm một lượng nhiễu xấp xỉ như vậy, qua các biên độ đo được. Chạy lại mô hình 200 lần với nhiễu mới, hiệu trung bình phân tán 0,04 ms. Vậy 0,04 ms chỉ vào cỡ một sai số chuẩn. Trong phạm vi của nhiễu, chu kì đo được và chu kì của phương pháp nhảy cóc khớp nhau ở mọi biên độ.

::: figure fig:ham-lab {fig=f5-07-lab width=1}
Số liệu mô phỏng của một chiếc điện thoại treo bằng hai sợi dây và thả từ góc 90 độ, lấy từ bộ dữ liệu phone-pendulum. (a) Tốc độ quay đọc từ con quay hồi chuyển trong 8 s đầu, sau khi đã trừ độ lệch nền. Điện thoại được thả lúc 1 s. (b) Chu kì của mỗi dao động theo biên độ của nó. Các chấm là chu kì đo được, đường cong màu đen là phương pháp nhảy cóc ở từng biên độ, và đường đứt nét là chu kì của dao động nhỏ $2\pi\sqrt{L/g} = 1{,}737$ s.
:::

Lần chạy của bạn sẽ khác ở ba điểm. Thứ nhất, điện thoại không phải là một chất điểm. Kích thước của nó làm con lắc dài thêm một chút về hiệu quả, thêm $I/(mL)$, trong đó $I$ là mômen quán tính của nó đối với tâm. Một điện thoại dài 15 cm thêm khoảng 2,5 mm vào 75 cm, và chu kì tăng 0,17 phần trăm. Thứ hai, các sợi dây giãn ra dưới lực kéo ở điểm thấp nhất của mỗi dao động. Thứ ba, điện thoại và các sợi dây chịu lực cản lớn hơn trong mô hình, nên dao động tắt nhanh hơn. Dù vậy, mỗi chu kì vẫn phải khớp với phương pháp nhảy cóc ở chính biên độ của nó. Đó là lí do phép phân tích lấy biên độ từ từng dao động.
