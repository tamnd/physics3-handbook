---
title: "Thực hành: một mạng điện trở"
source: content/F5-computational-physics/08-linear-algebra/06-lin-network-lab.md
source_hash: "a1f5fa1a"
translator: agent
reviewed_by: ""
---

Một chương trình mô phỏng mạch như SPICE làm cho cả một con chip việc mà @sec:ckt-node-voltages làm bằng tay cho vài điện trở. Nó viết một phương trình cân bằng dòng điện cho mỗi nút, gom các phương trình ấy thành một ma trận độ dẫn điện, rồi giải. Riêng phép giải đã chính xác đến khoảng 16 chữ số. Vì vậy, khi dự đoán và vôn kế không khớp nhau, lỗi nằm ở những con số đưa vào, hoặc ở những gì mô hình bỏ qua. Bài thực hành này lắp một mạng sáu điện trở trên bảng mạch cắm, dự đoán điện thế của ba nút tự do, rồi đo chúng. Trước khi lắp, chương trình tính xem mỗi chênh lệch có thể lớn đến đâu, theo từng nguyên nhân. Sau đó các số đọc được đối chiếu với danh sách ấy.

::: lab lab:lin-resistor-network (Một mạng điện trở) {kind=home kit=maker}
*Mục tiêu.* Lắp mạng ở @fig:lin-lab (a). Dự đoán điện thế của các nút b, c, d và dòng điện trong nhánh d-g bằng cách giải một hệ phương trình tuyến tính. Đo các đại lượng ấy, và giải thích mỗi chênh lệch bằng một nguyên nhân đã tìm ra trước khi đo.

*Dụng cụ.* Hai pin AA trong một hộp pin có dây nối, khoảng 3 V. Sáu điện trở 0,25 W, sai số 5 % hoặc 1 %. Hai điện trở 1,0 kΩ, và mỗi loại một điện trở 2,2 kΩ, 4,7 kΩ, 3,3 kΩ và 1,5 kΩ. Một bảng mạch cắm và các dây nối. Đồng hồ vạn năng số của bộ dụng cụ maker. Bài này giả định một đồng hồ 6000 số đếm, đọc 3 V đến 1 mV và 5 kΩ đến 1 Ω. Sách hướng dẫn của đồng hồ, để biết điện trở của thang mA. Một máy tính có Go, để chạy các bài kiểm tra của sổ tay.

*Các bước.*

1. Đo từng điện trở khi chưa lắp vào mạch, trên thang đo chứa được cả sáu, ở đây là 6 kΩ. Đặt điện trở trên bàn, hoặc cầm vào thân của nó. Ngón tay chạm cả hai chân sẽ thêm một đường song song. Ghi mỗi số đọc đến số đếm cuối cùng.
2. Lắp mạng trên bảng mạch cắm như ở @fig:lin-lab (a), chưa nối pin. Đặt một dây nối ngắn giữa đầu dưới của điện trở d-g và dây g. Ampe kế sẽ thay chỗ dây này ở bước 5.
3. Nối pin. Đặt que đo đen vào g và chọn thang 6 V. Đọc điện thế của a, ở dây + của hộp pin, rồi đọc điện thế của b, c và d.
4. Đọc lại điện thế của a. Nếu nó đổi quá một số đếm, ghi cả hai số đọc và dùng giá trị trung bình của chúng.
5. Chọn thang 6 mA, cắm que đỏ vào lỗ mA. Rút dây nối của bước 2 ra và đặt đồng hồ vào chỗ của nó. Đọc dòng điện. Sau đó cắm lại dây nối, và chuyển que đỏ về lỗ đo điện áp.
6. Tìm điện trở của thang mA trong sách hướng dẫn của đồng hồ. Nếu sách không ghi, chọn thang mA, với hai que đo ở các lỗ mA. Rồi đo giữa hai que đo bằng một đồng hồ thứ hai ở thang ôm.
7. Tháo pin ra. Chạy `TestMyNetwork` với các số đọc của bạn, như ở dưới.

::: safety
Hai pin AA không thể gây hại qua da, nhưng chúng có thể đẩy một dòng điện lớn qua chỗ chập mạch. Đừng bao giờ chạm hai dây của hộp pin vào nhau. Đừng bao giờ đặt đồng hồ ở thang đo dòng lên hai cực pin hay lên hai đầu một điện trở. Ampe kế là một điện trở nhỏ, nên nó làm chập pin, và cầu chì của nó bị đứt. Trước mỗi lần đo điện áp, hãy kiểm tra rằng que đỏ đang ở lỗ đo điện áp.
:::
:::

## Các phương trình của mạng

Định luật Kirchhoff nói rằng tổng các dòng điện đi ra khỏi một nút bằng không (@sec:cur-circuits). Chọn dây g làm đất, ở 0 V. Pin giữ cố định điện thế $V_a$ của nút a. Ba điện thế $V_b$, $V_c$ và $V_d$ là các ẩn. Viết $G = 1/R$ cho độ dẫn điện của mỗi điện trở. Ở nút b, dòng điện đi về a là $G_{ab}(V_b - V_a)$, dòng đi về c là $G_{bc}(V_b - V_c)$, và dòng đi về d là $G_{bd}(V_b - V_d)$. Tổng của chúng bằng không. Chuyển số hạng đã biết $G_{ab}V_a$ sang vế phải, và làm tương tự ở c và d:

$$ \begin{pmatrix} G_{ab} + G_{bc} + G_{bd} & -G_{bc} & -G_{bd} \\ -G_{bc} & G_{ac} + G_{bc} + G_{cd} & -G_{cd} \\ -G_{bd} & -G_{cd} & G_{bd} + G_{cd} + G_{dg} \end{pmatrix} \begin{pmatrix} V_b \\ V_c \\ V_d \end{pmatrix} = \begin{pmatrix} G_{ab}V_a \\ G_{ac}V_a \\ 0 \end{pmatrix} . $$ {#eq:lin-network}

Đây là ma trận của @sec:ckt-node-voltages. Nó là ma trận của lưới điện ở @fig:lin-opening thu nhỏ lại, với g ở vị trí của nút 1 của lưới. Nó đối xứng. Trên mỗi hàng, phần tử đường chéo lớn hơn tổng độ lớn của các phần tử còn lại. Đó là vì mỗi hàng chứa một độ dẫn điện nối tới a hoặc tới g mà không xuất hiện ở đâu khác. Một ma trận có tính chất này không suy biến, và phép khử trên nó không cần đổi hàng. Tệp kiểm tra lập ma trận và giải nó bằng `Solve` của @sec:lin-elimination:

```go file=examples/F5/linsolve/lab_test.go region=labsolve
// network gives the three balances of current at b, c and d, as a matrix of conductances and a right side, for the
// resistances r (ohms) and the voltage va of node a. A meter of input resistance rm on node k (0, 1, 2 for b, c, d)
// adds a path to the ground there; pass k = -1 for none. The burden rs of an ammeter in series with the resistor
// d-g adds to it.
func network(r []float64, va float64, k int, rm, rs float64) ([][]float64, []float64) {
    g := make([]float64, 6)
    for i := range g {
        g[i] = 1 / r[i]
    }
    g[5] = 1 / (r[5] + rs)
    a := [][]float64{
        {g[0] + g[2] + g[3], -g[2], -g[3]},
        {-g[2], g[1] + g[2] + g[4], -g[4]},
        {-g[3], -g[4], g[3] + g[4] + g[5]},
    }
    if k >= 0 {
        a[k][k] += 1 / rm
    }
    return a, []float64{g[0] * va, g[1] * va, 0}
}

// nodeVoltages solves the balances for the voltages of b, c and d.
func nodeVoltages(r []float64, va float64, k int, rm, rs float64) []float64 {
    v, _ := Solve(network(r, va, k, rm, rs))
    return v
}
```

Hai đối số thêm vào cho phép chương trình mô hình hóa các đồng hồ đo. Một vôn kế có điện trở vào $R_\mathrm{m}$ đặt ở nút k cộng thêm độ dẫn điện $1/R_\mathrm{m}$ vào phần tử đường chéo của nút ấy. Một ampe kế mắc nối tiếp với điện trở d-g cộng điện trở của nó, gọi là *điện trở gánh*, vào điện trở ấy.

## Các chênh lệch, tính trước khi chốt thiết kế

`Example_labDesign` chạy mô hình với các điện trở danh định và $V_a = 3{,}1$ V. Nó dự đoán $V_b = 2{,}538$ V, $V_c = 1{,}993$ V và $V_d = 1{,}065$ V. Sau đó nó thay đổi từng nguyên nhân một và ghi lại mỗi điện thế dịch đi bao nhiêu.

*Phép giải.* Số điều kiện của ma trận là $\kappa_\infty = 4{,}5$. Theo @sec:lin-condition, riêng phép giải mất chưa đến một trong 16 chữ số. Sai số của nó nhỏ hơn một micrôvôn rất nhiều. Chênh lệch nào bài thực hành tìm thấy cũng không phải do chương trình giải.

*Sai số của điện trở.* Một điện trở 5 % có thể lệch khỏi giá trị ghi trên nó đến 5 %. Chương trình thử mọi tổ hợp của sáu điện trở ở +5 % hoặc -5 %, tổng cộng 64 tổ hợp. Trường hợp xấu nhất làm $V_b$, $V_c$ và $V_d$ dịch 53, 76 và 71 mV. Con số ấy vượt năm mươi số đếm của đồng hồ. Vậy dự đoán từ vòng màu không đủ tốt, và bước 1 đo từng điện trở. Một số đọc đến 1 Ω là 0,1 % của 1 kΩ. Trường hợp xấu nhất với 0,1 % ở mọi điện trở làm các điện thế dịch 1,0, 1,5 và 1,4 mV, khoảng một số đếm. Cận ở @sec:lin-condition cũng được thỏa mãn. Một thay đổi tương đối của các độ dẫn điện có thể làm các điện thế thay đổi tương đối đến khoảng $\kappa$ lần chừng ấy. Trường hợp xấu nhất với 5 % làm $V_d$ dịch 6,7 %, dưới mức $4{,}5 \times 5\,\% = 22\,\%$.

*Đồng hồ ở thang ôm.* Phần phần trăm trong độ chính xác của một đồng hồ chủ yếu là một hệ số co giãn. Nó như nhau cho mọi số đọc trên cùng một thang (@sec:ckt-multimeter). Các điện thế của @eq:lin-network chỉ phụ thuộc vào tỉ số giữa các điện trở. Một hệ số chung cho cả sáu sẽ triệt tiêu.

*Đồng hồ đặt trên một nút.* Một vôn kế 10 MΩ hút một dòng nhỏ từ nút mà nó đo. Nó làm $V_b$, $V_c$ và $V_d$ giảm 0,18, 0,19 và 0,07 mV, chưa đến một số đếm. Đó là lí do các điện trở nằm trong khoảng từ 1 đến 10 kΩ. Sai số do tải tăng tỉ lệ với chúng. Những điện trở lớn gấp một trăm lần sẽ gây sai số do tải gần 18 mV, lớn ngang các chênh lệch mà bài thực hành này tìm kiếm.

*Pin.* Pin cấp cho mạng 1,07 mA. Qua điện trở trong 0,3 Ω, điện áp tụt 0,32 mV dưới tải này. Bài thực hành đọc $V_a$ khi mạng đã nối, nên độ tụt nằm sẵn trong số đọc, và nó không gây hại. Các bước 3 và 4 còn phát hiện được sự trôi chậm của pin. Các điện trở nhỏ hơn sẽ hút nhiều dòng hơn. Với 100 Ω, pin cấp khoảng 10 mA, và các tiếp điểm của bảng mạch cắm bắt đầu đáng kể.

*Đồng hồ ở thang vôn.* Mọi điện thế đều đọc trên cùng thang 6 V. Dự đoán tỉ lệ với số đọc $V_a$. Khi đó sai số hệ số co giãn của thang làm dự đoán và số đọc thay đổi theo cùng một hệ số, và nó triệt tiêu.

*Ampe kế.* Dòng điện trong d-g là 1,065 mA khi không có ampe kế. Điện trở gánh 10 Ω làm nó giảm còn 1,061 mA, tức 0,3 %, bốn số đếm trên thang 6 mA. Vậy dự đoán phải tính đến điện trở gánh. Ở đây các sai số hệ số co giãn không triệt tiêu. Dự đoán là $V_d/R_{dg}$, lấy từ thang vôn và thang ôm, còn số đọc lấy từ thang mA. Phép so sánh dòng điện kiểm tra ba thang của đồng hồ với nhau, chứ không kiểm tra chương trình giải.

Vậy kế hoạch được chốt trước khi lắp mạng. Với các điện trở danh định, các điện thế có thể lệch khỏi số đọc hàng chục milivôn. Với các điện trở đo được, chúng phải khớp trong khoảng 1,5 mV do các điện trở, cộng thêm một, hai số đếm của hai số đọc điện thế. Dòng điện phải khớp trong phạm vi sai số hệ số co giãn của ba thang, khi đã tính điện trở gánh.

## Bản ghi

*Số liệu mô phỏng.* Các con số trong mục này là số liệu mô phỏng, không phải phép đo. `Example_labSimulate` tạo ra chúng từ một mô hình. Nó rút các điện trở thật trong phạm vi 5 % quanh các giá trị danh định. Hai pin 1,56 V, mỗi pin có điện trở trong 0,15 Ω, tạo thành bộ pin. Đồng hồ có 6000 số đếm và một sai số hệ số co giãn trên mỗi thang. Điện trở vào của nó là 10 MΩ, và điện trở gánh của nó trên thang 6 mA là 10 Ω. Mỗi số đọc được làm tròn đến số đếm cuối cùng. Hãy tự làm thí nghiệm, và dùng số liệu của chính bạn.

Sáu điện trở đọc được 992, 2165, 4810, 3227, 1483 và 999 Ω, theo thứ tự a-b, a-c, b-c, b-d, c-d và d-g. Tất cả đều nằm trong phạm vi 5 % quanh giá trị danh định. Lệch nhiều nhất là điện trở 4,7 kΩ, cao hơn 2,3 %. Khi mạng đã nối, $V_a$ đọc được 3,124 V. Ampe kế trong d-g đọc được 1,078 mA. `Example_lab` giải @eq:lin-network với $V_a = 3{,}124$ V, một lần với các điện trở danh định và một lần với các điện trở đo được:

| nút | đo được (V) | R danh định (V) | chênh lệch (mV) | R đo được (V) | chênh lệch (mV) |
| --- | --- | --- | --- | --- | --- |
| b | 2,558 | 2,558 | -0,5 | 2,558 | +0,0 |
| c | 2,012 | 2,009 | -3,2 | 2,012 | +0,5 |
| d | 1,082 | 1,073 | -8,6 | 1,083 | +0,9 |

: Số liệu mô phỏng của điện thế ba nút, và dự đoán của @eq:lin-network từ các điện trở danh định và từ các điện trở đo được. Mỗi chênh lệch là dự đoán trừ số đọc, lấy từ `Example_lab`. {#tbl:lin-lab}

::: figure fig:lin-lab {fig=f5-08-lab width=1}
Bài thực hành với một mạng điện trở, số liệu mô phỏng. (a) Mạch điện. Một bộ pin nối đất g với nút a, và sáu điện trở nối các nút a, b, c, d và g. Một ampe kế mắc nối tiếp với điện trở d-g. Các giá trị tính bằng kΩ. Mỗi điện thế được đọc giữa nút của nó và g. (b) Dự đoán trừ số đọc mô phỏng của điện thế mỗi nút, tính bằng mV. Vòng tròn rỗng dùng các điện trở danh định, chấm đặc dùng các điện trở đo được. Các thanh xám là các trường hợp xấu nhất khi điện trở được đọc đến 0,1 %. Các trường hợp xấu nhất với điện trở 5 %, từ 53 đến 76 mV, nằm rất xa ngoài thang.
:::

Với các điện trở danh định, chênh lệch lớn nhất là 8,6 mV ở nút d (@fig:lin-lab (b)). Con số ấy chỉ bằng khoảng 1/8 trường hợp xấu nhất 71 mV ở đó. Sáu điện trở tình cờ lệch theo những hướng bù trừ nhau một phần. Với các điện trở đo được, các chênh lệch giảm còn 0,0, 0,5 và 0,9 mV. Mỗi giá trị đều nằm trong dải 1,0, 1,5 và 1,4 mV ứng với điện trở đọc đến 0,1 %. Chúng cũng nằm trong các số đếm cuối của các số đọc: một số đếm 1 mV ở $V_a$ và ở mỗi điện thế nút. Mô hình của mạng giải thích được mọi chênh lệch, xuống tới độ phân giải của đồng hồ.

Dòng điện kể câu chuyện thứ hai. Khi bỏ qua điện trở gánh, mô hình dự đoán 1,084 mA, cao hơn số đọc 1,078 mA là 6 µA. Với điện trở gánh 10 Ω, nó dự đoán 1,080 mA. Điện trở gánh giải thích được hai phần ba chênh lệch. Phần còn lại, 2 µA hay 0,2 %, là do đồng hồ. Mô hình tạo ra số liệu đọc điện trở thấp hơn 0,3 %, điện áp cao hơn 0,15 % và dòng điện cao hơn 0,2 %. Khi đó dự đoán $V_d/R_{dg}$ cao hơn khoảng 0,45 % và số đọc cao hơn 0,2 %. Khoảng 0,25 % giữa chúng là 2,7 µA, khớp với chênh lệch tìm được trong phạm vi số đếm cuối. Một đồng hồ thật không cho bạn biết các sai số hệ số co giãn của nó. Bảng thông số chỉ cho các cận của chúng, và chênh lệch của dòng điện phải nằm trong tổng của ba cận ấy.

## Mạng của riêng bạn

Mở một cửa sổ dòng lệnh trong thư mục `examples` của sổ tay. Với số liệu mô phỏng ở trên, chạy `NET_R="992 2165 4810 3227 1483 999" NET_V="3.124 2.558 2.012 1.082" NET_I=1.078 NET_RS=10 go test ./F5/linsolve -run TestMyNetwork -v`, và thay vào đó các số đọc của bạn. `NET_R` chứa sáu điện trở tính bằng ôm, theo thứ tự a-b, a-c, b-c, b-d, c-d và d-g. `NET_V` chứa $V_a$, $V_b$, $V_c$ và $V_d$ tính bằng vôn. `NET_I` là dòng điện tính bằng mA và `NET_RS` là điện trở gánh tính bằng ôm. Trên Windows, hãy đặt bốn giá trị bằng lệnh `set` trước. Với số liệu mô phỏng, bài kiểm tra in ra các hàng của @tbl:lin-lab và ba dòng điện.

Các chênh lệch của bạn sẽ khác những con số này. Nếu một chênh lệch với các điện trở đo được lớn hơn khoảng 2 mV, danh sách thiết kế chỉ ra nguyên nhân. Có thể một điện trở đã được đo khi ngón tay chạm vào chân của nó. Có thể một tiếp điểm của bảng mạch cắm bị lỏng, và một phép đo điện áp qua tiếp điểm ấy sẽ cho thấy. Có thể pin đã trôi giữa bước 3 và bước 4. Một đồng hồ 2000 số đếm chỉ đọc 3 V đến 10 mV. Nó vẫn thấy được hàng chục milivôn mà sai số của điện trở có thể gây ra, nhưng không thấy được các chênh lệch khi dùng điện trở đo được.
