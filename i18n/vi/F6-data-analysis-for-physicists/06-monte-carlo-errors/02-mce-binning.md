---
title: Chia khối
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/02-mce-binning.md
source_hash: "a4514c35"
translator: agent:m1ch08
reviewed_by: ""
---

Thời gian tích phân cần hàm tự tương quan và một cửa sổ để cắt tổng của nó. Một phương pháp đơn giản hơn cho cùng sai số ấy từ chính chuỗi, mà không cần đến cả hai thứ đó. Cắt chuỗi thành các khối, lấy trung bình của mỗi khối, và coi các trung bình khối là dữ liệu. Cách làm này gọi là **phân tích chia khối**, còn có tên là phương pháp khối hay phương pháp trung bình lô, và là phương pháp mà phần lớn các chương trình dùng. Mục này cho thấy vì sao nó hiệu quả và cách đọc kết quả của nó.

## Các khối dài dần

Cắt chuỗi $N$ bước thành $N/b$ khối, mỗi khối $b$ bước, và gọi $m_j$ là trung bình của khối $j$. Trung bình của các trung bình khối chính là trung bình của chuỗi. Độ tản mát của chúng cho một sai số của trung bình ấy, như thể chúng độc lập:
$$ \epsilon(b) = \frac{s_m}{\sqrt{N/b}} , $$ {#eq:mce-blocks}
trong đó $s_m$ là độ lệch chuẩn của $N/b$ trung bình khối. Với $b = 1$, các khối chính là các điểm, và $\epsilon(1)$ là sai số ngây thơ $\sigma/\sqrt{N}$. Hàm `Blocks` tính $\epsilon(b)$, và nó bỏ đi các bước còn thừa ở cuối:

```go file=examples/F6/mcerr/mcerr.go region=blocks
// Blocks returns the error of the mean of x from blocks of b steps: the standard deviation of the means of the
// n/b blocks over the square root of n/b. Steps left over at the end are dropped. For b = 1 it is the error of
// independent draws, SD(x)/sqrt(n).
func Blocks(x []float64, b int) float64 {
    nb := len(x) / b
    means := make([]float64, nb)
    for j := range means {
        means[j] = Mean(x[j*b : (j+1)*b])
    }
    return SD(means) / math.Sqrt(float64(nb))
}
```

Các khối ngắn cho sai số quá nhỏ, vì các trung bình khối kề nhau tương quan với nhau mạnh như các điểm. Các khối dài sửa được điều này. Theo @eq:mce-tauint, một khối gồm $b \gg \tau_\mathrm{int}$ bước có trung bình với phương sai $2\tau_\mathrm{int}\sigma^2/b$. Hai trung bình khối như vậy chỉ chung nhau vài bước gần biên chung của chúng, nên gần như độc lập. Khi đó độ tản mát của các trung bình khối cho $\epsilon(b) = \sigma\sqrt{2\tau_\mathrm{int}/N}$, tức sai số thật, dù $b$ bằng bao nhiêu. Vậy $\epsilon(b)$ leo lên khi $b$ tăng, rồi dừng lại ở một vùng phẳng. Độ cao của vùng phẳng là sai số của trung bình.

Với chuỗi AR(1), đoạn leo lên này được biết chính xác. Áp dụng @eq:mce-var-mean cho một khối $b$ bước, với $\rho(k) = \phi^k$. Tổng lại là một cấp số nhân, và $b$ lần phương sai của một trung bình khối là
$$ F(b) = 1 + 2 \sum_{k=1}^{b-1} \left(1 - \frac{k}{b}\right) \phi^k = 2\tau_\mathrm{int} - \frac{2\phi\,(1 - \phi^b)}{b\,(1 - \phi)^2} . $$ {#eq:mce-block-ar1}
Sai số từ các khối $b$ bước là $\sigma\sqrt{F(b)/N}$, chạy từ $\sigma/\sqrt{N}$ khi $b = 1$ đến $\sigma\sqrt{2\tau_\mathrm{int}/N}$ khi $b$ lớn. Với $\phi = 0.9$, $F$ bằng 1 khi $b = 1$, 7,28 khi $b = 10$, 17,2 khi $b = 100$, và 18,82 khi $b = 1000$, so với $2\tau_\mathrm{int} = 19$. Sự tiến lại gần diễn ra chậm. Với $b$ lớn, $F(b)/2\tau_\mathrm{int}$ gần bằng $1 - 9.47/b$, nên sai số từ các khối 100 bước vẫn còn thiếu 5 phần trăm so với vùng phẳng.

## Vùng phẳng của sai số

Ô (a) của @fig:mce-plateau vẽ $\epsilon(b)$ cho chuỗi AR(1) gồm $2^{20}$ bước của @sec:mce-autocorrelation, với $b = 1, 2, 4, \dots, 65\,536$. Phép kiểm thử `TestAR1Chain` kiểm tra các giá trị:

| Độ dài khối $b$ | 1 | 16 | 64 | 256 | 512 | 1024 | 4096 | 16 384 |
|---|---|---|---|---|---|---|---|---|
| Số khối $N/b$ | 1 048 576 | 65 536 | 16 384 | 4096 | 2048 | 1024 | 256 | 64 |
| $\epsilon(b)$ | 0,00097 | 0,00305 | 0,00391 | 0,00414 | 0,00417 | 0,00416 | 0,00438 | 0,00371 |
| $\sqrt{F(b)/N}$, $\sigma = 1$ | 0,00098 | 0,00306 | 0,00393 | 0,00418 | 0,00422 | 0,00424 | 0,00425 | 0,00426 |

Các sai số đo được bám theo đường cong chính xác tới $b = 1024$, và nằm gần 0,0042 từ $b = 256$ trở đi. Đó chính là sai số 0,0042 mà thời gian tích phân đã cho. Quá $b = 4096$, các điểm tản mát. Bản thân độ tản mát của chỉ 64 trung bình khối cũng bất định, chừng $1/\sqrt{2 \times 63} = 9$ phần trăm. Sai số tại $b = 16\,384$ thấp hơn 13 phần trăm, một thăng giáng bằng 1,5 lần độ bất định ấy.

Vậy vùng phẳng có hai đầu. Ở bên trái, các khối ngắn hơn khoảng $20\tau_\mathrm{int}$ cho sai số quá nhỏ. Ở bên phải, một vài khối dài cho sai số nhiều nhiễu. Một chuỗi cần đủ chỗ giữa hai đầu ấy: các khối dài ít nhất $20\tau_\mathrm{int}$ bước, và ít nhất khoảng một trăm khối như vậy. Do đó chuỗi phải chạy cỡ $2000\,\tau_\mathrm{int}$ bước. Độ cao của vùng phẳng cũng cho thời gian. Từ $b = 512$, ta có $\tau_\mathrm{int} = \tfrac12 \left[\epsilon(512)/\epsilon(1)\right]^2 = 9.15$, gần với 9,28 của cửa sổ Sokal.

::: figure fig:mce-plateau {fig=f6-06-plateau width=1}
Sai số của trung bình từ các khối $b$ bước, với $b$ từ 1 đến 65 536 theo các lũy thừa của 2. (a) Chuỗi AR(1) gồm $2^{20}$ bước với $\phi = 0.9$. Các chấm là $\epsilon(b)$, với các thanh $\epsilon/\sqrt{2(N/b - 1)}$ cho độ bất định của độ tản mát của $N/b$ trung bình khối. Đường liền là giá trị chính xác $\sqrt{F(b)/N}$ với $\sigma = 1$ thật, và đường nét đứt là vùng phẳng $\sqrt{19/N} = 0.00426$ của nó. (b) Hai chuỗi của @fig:mce-opening, tính theo đơn vị sai số từ $\hat\tau$, lần lượt là 0,0079 và 0,079. Chuỗi đã chỉnh tới vùng phẳng gần $b = 64$. Chuỗi rụt rè còn leo lên cho tới $b = 8192$.
:::

Ô (b) áp dụng phương pháp cho hai chuỗi của @fig:mce-opening. Các sai số được vẽ theo đơn vị sai số từ $\hat\tau$, để mỗi vùng phẳng đều phải nằm ở 1. Chuỗi đã chỉnh, với $\hat\tau = 2.39$, tới vùng phẳng khi $b = 64$, và giữ trong khoảng từ 0,98 đến 1,00 lần sai số 0,0079 cho tới $b = 2048$. Chuỗi rụt rè, với $\hat\tau = 241$, leo lâu hơn nhiều. Sai số của nó là 0,068 khi $b = 1024$ và 0,076 khi $b = 4096$, rồi chững lại ở 0,0805 với $b = 8192$ và 16 384. Các khối ấy dài gấp 34 và 68 lần $\tau_\mathrm{int}$, và chỉ có 122 và 61 khối. Vùng phẳng của chuỗi rụt rè chỉ vừa đủ hiện ra, đúng như quy tắc $2000\,\tau_\mathrm{int}$ bước dự đoán cho một chuỗi dài $4150\,\tau_\mathrm{int}$.

Nhân đôi độ dài khối cũng giống như thay mỗi cặp điểm kề nhau bằng trung bình của chúng. Flyvbjerg và Petersen đã biến điều này thành một công thức [@flyvbjerg1989]. Rút gọn chuỗi còn một nửa hết lần này đến lần khác, và ở mỗi bước tính sai số ngây thơ của chuỗi đã rút gọn. Các sai số leo lên rồi dừng, như trong @fig:mce-plateau, và vùng phẳng là sai số của trung bình. Công thức của họ và các khối $2^k$ bước cho cùng những con số.

## Các khối trong một hình động

@fig:mce-blocks là một chuỗi AR(1) gồm 4096 bước với $\phi = 0.9$. Ô (a) vẽ 256 bước đầu tiên của nó cùng trung bình của các khối 16 bước. Ô (b) vẽ sai số từ các khối có mọi độ dài từ 1 đến 512 bước, theo đơn vị sai số thật $\sqrt{19/4096} = 0.068$. Các khối 16 bước cho 0,047, tức 0,69 lần sai số thật. Chuỗi có 256 khối như vậy, và độ tản mát của chúng chính xác, nhưng nó đo sai thứ cần đo.

Trong hình động, bạn chọn độ tương quan và độ dài của các khối. Với các khối 128 bước, sai số đạt 0,95 lần sai số thật, từ 32 khối. Với các khối 512 bước, chỉ còn lại 8 khối, và sai số tụt xuống 0,77 do tình cờ. Với $\phi = 0$, mọi độ dài khối tới 256 bước đều cho sai số thật trong phạm vi khoảng 5 phần trăm. Với $\phi = 0.99$, chuỗi 4096 bước quá ngắn để có vùng phẳng nào, vì $\tau_\mathrm{int} = 99.5$. Ngay cả các khối 512 bước cũng chỉ cho 0,70 lần sai số thật.

::: figure fig:mce-blocks {fig=f6-06-blocks width=1 interactive=mce-blocks}
Sai số của một trung bình từ các khối, cho một chuỗi AR(1) gồm 4096 bước với $\phi = 0.9$. (a) Đoạn 256 bước đầu tiên, với trung bình của mỗi khối 16 bước vẽ thành một đoạn ngang trải dài trên khối của nó. (b) Sai số từ các khối $b$ bước, theo đơn vị sai số thật $\sqrt{2\tau_\mathrm{int}/4096} = 0.068$. Các chấm được đo trên chuỗi, và đường liền là giá trị chính xác $\sqrt{F(b)/2\tau_\mathrm{int}}$ của @eq:mce-block-ar1. Chấm lớn là độ dài khối của ô (a), 16 bước, tại đó sai số từ các khối bằng 0,69 lần sai số thật.
:::

::: check chk:mce-binning
1. Một chuỗi 100 000 bước có $\tau_\mathrm{int} = 30$. Những độ dài khối nào đủ dài, và mỗi độ dài để lại bao nhiêu khối?
2. Sai số ngây thơ của một chuỗi là 0,002, và vùng phẳng của các khối nằm ở 0,010. Thời gian $\tau_\mathrm{int}$ bằng bao nhiêu?
3. Với một chuỗi $10^5$ bước, các khối 1000 bước và các khối 10 000 bước cho sai số 0,051 và 0,052. Vùng phẳng đã đạt tới chưa?
:::
