---
title: Khi lấy mẫu lại thất bại
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/05-mce-failures.md
source_hash: "67e70198"
translator: agent:m1ch08
reviewed_by: ""
---

Bootstrap và phương pháp jackknife thay một công thức bằng dữ liệu. Chúng dùng được khi mẫu là một hình ảnh trung thực của mật độ đã sinh ra nó, và khi thống kê thay đổi trơn theo các số đo. Mục này lần lượt phá vỡ từng điều kiện. Các số đo có tương quan, thống kê nhảy bậc, hoặc mẫu quá nhỏ để phản ánh bất cứ điều gì.

## Các số đo có tương quan

Bootstrap từng điểm coi các điểm của một chuỗi là độc lập. Lấy một chuỗi AR(1) gồm 16 384 bước với $\phi = 0.9$. Sai số chính xác của trung bình của nó là 0,0340, còn bootstrap từng điểm cho 0,0076, tức sai số ngây thơ. Bootstrap theo khối của @sec:mce-bootstrap cắt chuỗi thành các khối $b$ bước và rút nguyên các khối, để tương quan bên trong một khối được giữ lại [@kunsch1989]:

```go file=examples/F6/mcerr/jackknife.go region=blockboot
// BlockBoot is Bootstrap for a chain: it cuts x into len(x)/b blocks of b steps, draws that many blocks with
// replacement, and joins them into a new chain of the same length. Within a block the correlation survives.
func BlockBoot(x []float64, b int, stat func([]float64) float64, nb int, rng *rand.Rand) []float64 {
    m := len(x) / b
    vals := make([]float64, nb)
    y := make([]float64, m*b)
    for k := range vals {
        for j := 0; j < m; j++ {
            copy(y[j*b:(j+1)*b], x[rng.IntN(m)*b:])
        }
        vals[k] = stat(y)
    }
    return vals
}
```

@fig:mce-block-boot cho thấy sai số của nó theo $b$, bên cạnh sai số từ các khối của @sec:mce-binning. Hai sai số leo lên cùng nhau và tới vùng phẳng tại $b = 256$, với 0,0346 và 0,0335. Chuỗi có 64 khối với độ dài ấy. Tại $b = 1024$ chỉ còn 16 khối, và cả hai sai số tụt xuống khoảng 0,028 do tình cờ. Bootstrap theo khối cần một chuỗi dài như phương pháp khối. Chuỗi này, với $\tau_\mathrm{int} = 9.5$, chạy khoảng $1700\,\tau_\mathrm{int}$ bước, hơi ngắn so với $2000\,\tau_\mathrm{int}$ của @sec:mce-binning. Vì thế vùng phẳng của nó ngắn. Đổi lại, nó cho sai số của một thống kê bất kì của chuỗi, không chỉ của trung bình.

::: figure fig:mce-block-boot {fig=f6-06-block-boot width=1}
Sai số của trung bình của một chuỗi AR(1) gồm 16 384 bước với $\phi = 0.9$, theo độ dài $b$ của các khối. Các chấm: bootstrap theo khối với 2000 mẫu. Các vòng tròn: sai số từ các khối. Đường cong là sai số chính xác từ các khối $b$ bước, và đường đứt nét là sai số chính xác của trung bình, 0,0340. Với $b = 1$, hai phương pháp cho 0,0076 và 0,0078, tức sai số ngây thơ.
:::

Phương pháp jackknife thất bại theo cùng cách. Bỏ ra một điểm của chuỗi cho sai số ngây thơ, vì các điểm lân cận của nó vẫn ở lại. Bỏ ra từng khối $b$ bước một cho jackknife theo khối [@kunsch1989]. Với trung bình, sai số của nó đúng bằng sai số từ các khối (@exr:mce-block-jack). Với cả hai phương pháp, cách chữa là các khối, và các khối phải dài so với $\tau_\mathrm{int}$.

## Các thống kê nhảy bậc

Trung vị của 15 chu kì nhảy từ số đo này sang số đo khác. Bootstrap đã xoay xở được với điều đó ở @sec:mce-bootstrap, nhưng phương pháp jackknife thì không. Bỏ ra một số đo nằm dưới trung vị, thì trung vị của 14 số đo còn lại là trung bình của số đo thứ tám và thứ chín cũ, 2,03 s. Bỏ ra bất kì số đo nào khác, thì nó là trung bình của số đo thứ bảy và thứ tám, 2,015 s. Vậy 15 trung vị jackknife chỉ nhận hai giá trị. Sai số từ @eq:mce-jack-error là 0,028 s, so với 0,024 s từ bootstrap. Phép hiệu chỉnh độ chệch thì vô lí: $\theta_\mathrm{J} = 2.142$ s, dài hơn cả số đo dài nhất. Efron đã chứng tỏ rằng sai số jackknife của một trung vị không tiến tới sai số thật khi $N$ tăng [@efron1982].

Số đo lớn nhất cũng đánh bại cả bootstrap. Rút 50 số đo phân bố đều giữa 0 và 1, để đầu mút thật của mật độ là 1. Số đo lớn nhất trong 50 số đo là 0,9996, và các số đo kế tiếp là 0,9795 và 0,9538. Một mẫu bootstrap bỏ sót số đo lớn nhất với xác suất $(1 - 1/50)^{50} = 0.364$. Vậy 63,6 phần trăm số mẫu chứa nó, và giá trị lớn nhất của chúng đúng bằng 0,9996. Trong 10 000 mẫu bootstrap, có 6321 mẫu như thế.

@fig:mce-boot-max so sánh các giá trị lớn nhất bootstrap với mật độ thật của số đo lớn nhất trong 50 số đo, $50\,x^{49}$. Mật độ ấy trơn, có trung bình $50/51 = 0.980$ và độ lệch chuẩn 0,0192. Các giá trị lớn nhất bootstrap chồng lên vài số đo, và không giá trị nào nằm trên số đo lớn nhất. Độ lệch chuẩn của chúng, 0,0170, có cỡ đúng, vì các khoảng trống giữa các số đo trên cùng có cỡ ấy. Hình dạng thì sai, và bootstrap không thể thấy rằng đầu mút nằm trên mọi số đo. Số đo lớn nhất phụ thuộc vào mép của mật độ, và mẫu hầu như không chứa thông tin gì về mép ấy. Muốn có sai số cho nó thì cần một mô hình của mép.

::: figure fig:mce-boot-max {fig=f6-06-boot-max width=1}
Giá trị lớn nhất của 10 000 mẫu bootstrap của 50 số đo rút đều giữa 0 và 1, đếm trong các ô rộng 0,002. Cột cao: 6321 mẫu có giá trị lớn nhất là số đo lớn nhất, 0,9996. Các cột nhỏ: các số đo kế tiếp, 0,9795, 0,9538 và thấp hơn. Đường cong là mật độ thật của số đo lớn nhất trong 50 số đo, $50\,x^{49}$, đổi thang theo cùng các ô. Đường đứt nét là đầu mút thật, 1. Có năm mẫu rơi xuống dưới 0,90, ra ngoài thang.
:::

## Các mẫu nhỏ

Một mẫu ba số đo là một hình ảnh kém của bất kì mật độ nào. Bảng đếm số lần khoảng phân vị 95 phần trăm chứa trung bình thật, trên 4000 mẫu gồm $N$ số đo phân bố chuẩn. Mỗi khoảng dùng $B = 1000$. Bên cạnh nó là khoảng $\bar x \pm 1.96\,s/\sqrt N$ và khoảng Student $\bar x \pm t\,s/\sqrt N$, với hệ số $t$ của Student cho $N - 1$ bậc tự do (@sec:rpt-dof).

| $N$ | khoảng phân vị | $\bar x \pm 1.96\,s/\sqrt N$ | khoảng Student |
| --- | --- | --- | --- |
| 3 | 0,741 | 0,813 | 0,946 |
| 5 | 0,833 | 0,875 | 0,950 |
| 10 | 0,901 | 0,919 | 0,948 |
| 15 | 0,918 | 0,932 | 0,952 |
| 30 | 0,934 | 0,937 | 0,947 |

Với ba số đo, khoảng phân vị chỉ chứa trung bình thật 74 lần trong 100. Nó có hai lỗi. Nó dùng độ tản mát với $1/N$, quá hẹp theo hệ số $\sqrt{(N - 1)/N}$. Và nó dùng các đuôi của mẫu, trong khi mẫu không có đuôi: ba số đo không thể cho thấy mật độ trải xa tới đâu. Bootstrap không thể thêm vào thứ mà mẫu thiếu. Khoảng Student biết rằng $s$ bất định, và với các số đo phân bố chuẩn nó chính xác, trong phạm vi sai số ngẫu nhiên 0,003 của các mô phỏng. Ngay cả với 30 số đo, khoảng phân vị cũng chỉ chứa trung bình 93 lần trong 100. Các khoảng cải tiến của Efron và Tibshirani sửa được một phần sự thiếu hụt này [@efron1993]. Với trung bình của một vài số đo phân bố chuẩn, hãy dùng khoảng Student.

Ba thất bại có chung một nguyên nhân. Bootstrap coi mẫu là mật độ, còn phương pháp jackknife coi các thay đổi nhỏ của mẫu là độ tản mát của nó. Ở chỗ mẫu là một hình ảnh kém của mật độ, cả hai đều thừa hưởng các lỗi của mẫu. Không số mẫu $B$ nào sửa được điều đó.

::: check chk:mce-failures
1. Một chuỗi có $\tau_\mathrm{int} = 20$. Bootstrap theo khối với các khối 50 bước có an toàn không?
2. Vì sao 15 trung vị jackknife của các chu kì chỉ nhận hai giá trị?
3. Tỉ lệ các mẫu bootstrap gồm 200 số đo có chứa số đo lớn nhất là bao nhiêu?
:::
