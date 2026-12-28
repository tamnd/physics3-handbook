---
title: Giếng nào cũng giải được bằng ma trận
source: content/Q2-quantum-mechanics/02-stationary-states/06-sst-matrix.md
source_hash: "2e51309e"
translator: agent
reviewed_by: ""
---

Cách vẽ đường tròn chỉ dùng được cho một loại giếng. Giếng thật có mép tròn, có bậc, có dốc, có giếng khác ở bên cạnh, và phần lớn không có công thức nào. Máy tính không ngại chuyện đó. Nó thay đường thẳng bằng một hàng điểm, và thay phương trình Schrödinger bằng một ma trận. Phần này lập trường hợp nhỏ nhất bằng tay, chuyển nó thành một chương trình ngắn, rồi cho biết bạn có thể tin kết quả đến đâu.

## Một hàng điểm

Đặt các điểm trên trục $x$, hai điểm cạnh nhau cách nhau một bước $h$. Gọi $\psi_j$ là giá trị của hàm sóng tại điểm số $j$. Máy tính chỉ biết những giá trị này, nên đạo hàm bậc hai phải tính được từ chúng.

Dùng chuỗi Taylor, đi một bước sang phải và một bước sang trái:
$$ \psi_{j\pm1} = \psi_j \pm h\psi'_j + \frac{h^2}{2}\psi''_j \pm \frac{h^3}{6}\psi'''_j + \frac{h^4}{24}\psi''''_j \pm \dots $$
Cộng hai dòng ấy lại. Các số hạng bậc lẻ triệt tiêu, và
$$ \psi''_j \approx \frac{\psi_{j+1} - 2\psi_j + \psi_{j-1}}{h^2} . $$ {#eq:sst-second-difference}
Bạn có thể hiểu công thức này mà không cần biến đổi gì. Trung bình của hai điểm hai bên là $\tfrac12(\psi_{j+1} + \psi_{j-1})$. Nếu $\psi_j$ nằm cao hơn trung bình ấy, thì đường cong uốn xuống ở đó, và đạo hàm bậc hai âm (@fig:sst-second-difference).

::: figure fig:sst-second-difference {fig=q2-02-second-difference width=0.8}
Ba điểm cạnh nhau của một đường cong. Điểm giữa nằm cao hơn đoạn thẳng nối hai điểm kia một đoạn $s$. Sai phân bậc hai bằng $-2s/h^2$.
:::

Thay @eq:sst-second-difference vào @eq:sst-tise. Tại mỗi điểm,
$$ -\varepsilon\psi_{j-1} + (2\varepsilon + U_j)\,\psi_j - \varepsilon\psi_{j+1} = E\psi_j , \qquad \varepsilon = \frac{\hbar^2}{2mh^2} . $$ {#eq:sst-grid}
Ở đây $U_j$ là thế năng tại điểm ấy. Năng lượng $\varepsilon$ là của lưới, không phải của hạt. Với electron và bước $\qty{0.1}{nm}$, nó bằng $\qty{3.81}{eV}$.

Bạn đã gặp phương trình này. Một dãy vật nối nhau giữa hai vách tuân theo @eq:chn-chain, và ma trận của nó có số 2 trên đường chéo, số $-1$ ở hai bên. Electron trên lưới cũng chính là dãy vật ấy. Giá trị $\psi_j$ đóng vai độ dời, $E$ đóng vai $\omega^2$, còn $U_j$ như một lò xo thêm vào để giữ vật $j$ ở chỗ của riêng nó. Các trạng thái của giếng là các mode của dãy.

## Bốn điểm, tính bằng tay

Lấy cái hộp $\qty{1}{nm}$ của @ex:sst-nanobox với chỉ bốn điểm bên trong. Khi đó $h = \qty{0.2}{nm}$ và $\varepsilon = \qty{0.952}{eV}$. Hai vách là các điểm 0 và 5, ở đó $\psi = 0$. Bên trong $U = 0$, nên @eq:sst-grid trở thành
$$ \varepsilon\begin{pmatrix} 2 & -1 & 0 & 0 \\ -1 & 2 & -1 & 0 \\ 0 & -1 & 2 & -1 \\ 0 & 0 & -1 & 2 \end{pmatrix} \begin{pmatrix} \psi_1 \\ \psi_2 \\ \psi_3 \\ \psi_4 \end{pmatrix} = E \begin{pmatrix} \psi_1 \\ \psi_2 \\ \psi_3 \\ \psi_4 \end{pmatrix} . $$ {#eq:sst-four}
Các mức năng lượng là các trị riêng của ma trận này.

::: example ex:sst-four-points (Hộp có bốn điểm)
Hãy tìm bốn mức, và so sánh chúng với các mức của hộp thật.

Hộp có gương ở giữa, nên mỗi trạng thái hoặc chẵn hoặc lẻ. Trạng thái chẵn có các giá trị $(u, v, v, u)$. Đặt $\lambda = E/\varepsilon$, hai hàng đầu của @eq:sst-four cho
$$ 2u - v = \lambda u , \qquad -u + v = \lambda v . $$
Từ phương trình thứ nhất, $v = (2 - \lambda)u$. Thay vào phương trình thứ hai: $\lambda^2 - 3\lambda + 1 = 0$, nên $\lambda = \tfrac12(3 \mp \sqrt5) = 0{,}382$ và 2,618. Trạng thái lẻ có các giá trị $(u, v, -v, -u)$. Làm tương tự, ta được $\lambda^2 - 5\lambda + 5 = 0$, nên $\lambda = 1{,}382$ và 3,618.

Theo thứ tự, các mức là 0,364; 1,32; 2,49 và $\qty{3.45}{eV}$. Các mức thật là 0,376; 1,50; 3,38 và $\qty{6.02}{eV}$. @fig:sst-four-points vẽ ba trong bốn trạng thái ấy.
:::

::: figure fig:sst-four-points {fig=q2-02-four-points width=1}
Các trạng thái của hộp trên lưới bốn điểm (các chấm), cùng với trạng thái thật (đường cong). (a) Trạng thái thứ nhất. (b) Trạng thái thứ hai. (c) Trạng thái thứ tư: hai chấm cạnh nhau nằm ở hai phía của trục, và lưới không theo kịp các chỗ uốn.
:::

Mức thấp nhất chỉ sai 3 phần trăm, mà ta chỉ dùng bốn con số. Mức thứ tư sai đến 43 phần trăm. @fig:sst-four-points cho thấy vì sao. Trạng thái thứ nhất là một cái vòm rộng, và bốn điểm vẽ được nó khá tốt. Trạng thái thứ tư có hai bước sóng trọn trong hộp, và giữa hai điểm nó đã kịp quay đầu. Lưới chỉ thấy những gì rộng hơn vài bước.

## Một chương trình biết đếm

Với một trăm điểm, không ai tính bằng tay. Một thư viện có sẵn tìm được mọi trị riêng của một ma trận chỉ bằng một lời gọi. Nhưng với lưới có một cách ngắn hơn, và nó dùng điều bạn đã biết về các nút.

Giải @eq:sst-grid để tìm giá trị ở bên phải:
$$ \psi_{j+1} = \left(2 + \frac{U_j - E}{\varepsilon}\right)\psi_j - \psi_{j-1} . $$ {#eq:sst-step}
Đây chính là phép bắn, như trong @fig:sst-shooting. Chọn $E$, bắt đầu ở vách trái với $\psi_0 = 0$ và $\psi_1 = 1$, rồi tính lần lượt từng giá trị. Sau đó đếm xem trên đường đến vách phải dấu đã đổi bao nhiêu lần. Mỗi mức nằm dưới $E$ đã đưa một nút vào trong hộp. Vậy số lần đổi dấu chính là số mức nằm dưới $E$.

Hàm `Below` trong ví dụ `wells` làm việc này. Hàm `Level` thì tìm mức số $n$ bằng cách chia đôi một khoảng. Nếu có ít nhất $n$ mức nằm dưới điểm giữa, thì mức cần tìm ở nửa dưới. Nếu không, nó ở nửa trên.

```go file=examples/Q2/wells/wells.go region=level
// Below counts the levels below the energy e. The list u holds the potential
// at the inner points of the grid, and eps is hbar^2/(2 m h^2).
func Below(e float64, u []float64, eps float64) int {
    n, last, psi := 0, 0.0, 1.0
    for _, uj := range u {
        next := (2+(uj-e)/eps)*psi - last // one step of the recurrence
        if (next < 0) != (psi < 0) {
            n++ // a node between two points
        }
        last, psi = psi, next
    }
    return n
}

// Level finds the level number n between the energies lo and hi.
func Level(n int, u []float64, eps, lo, hi float64) float64 {
    for i := 0; i < 60; i++ {
        mid := (lo + hi) / 2
        if Below(mid, u, eps) >= n {
            hi = mid
        } else {
            lo = mid
        }
    }
    return lo
}
```

Sáu mươi lần chia đôi thu khoảng ấy nhỏ lại $10^{18}$ lần. Với một nghìn điểm, máy tính cần chưa đến một mili giây. Danh sách `u` chứa thế năng tại các điểm, và bạn có thể đặt vào đó bất kì thế năng nào.

## Kết quả tốt đến đâu?

Chương trình nào cũng cho ra một con số. Chính bạn phải tìm xem bao nhiêu chữ số trong đó là đúng. Ở đây có ba nguồn sai số, và mỗi nguồn có một phép thử riêng.

*Bước lưới.* Số hạng đầu tiên mà @eq:sst-second-difference bỏ đi là $h^2\psi''''/12$. Với một sóng có số sóng $k$, vì thế động năng tính ra nhỏ hơn giá trị thật một phần
$$ \frac{\Delta E}{E} \approx -\frac{(kh)^2}{12} = -\frac{\pi^2}{3}\left(\frac{h}{\lambda}\right)^2 . $$ {#eq:sst-grid-error}
Với 20 điểm trên mỗi bước sóng, sai số là 0,8 phần trăm. Phần có ích ở đây là số mũ 2. Bước nhỏ đi một nửa thì sai số còn một phần tư. Vậy hãy chạy chương trình hai lần, với $h$ và với $h/2$. Hiệu của hai kết quả bằng khoảng ba phần tư sai số của kết quả đầu.

*Hai vách ở xa.* Lưới phải kết thúc ở đâu đó, và ở đó $\psi = 0$. Đó là một vách cứng mà giếng thật không có. Hãy đặt nó cách mép giếng vài lần độ dài đuôi $1/\kappa$. Rồi dời nó ra xa hơn và xem các chữ số có thay đổi không.

*Mép giếng.* Nếu thế năng nhảy đúng tại một điểm của lưới, bạn đặt giá trị nào vào điểm ấy? @tbl:sst-grid cho thấy điều đó với giếng $\qty{0.5}{nm}$, $\qty{10}{eV}$. Khi điểm ở mép nhận trọn $\qty{10}{eV}$, giếng bị hẹp đi một phần của bước lưới, và các mức cao hơn giá trị đúng. Sai số này chỉ giảm tỉ lệ với $h$. Khi điểm ấy nhận trung bình của hai bên, $\qty{5}{eV}$, sai số lại giảm theo $h^2$ (@fig:sst-grid-error).

| Bước $h$ (nm) | $E_1$, mép ở 10 eV | $E_1$, mép ở 5 eV | $E_3$, mép ở 5 eV |
| --- | --- | --- | --- |
| 0,05 | 1,093 | 0,984 | 7,822 |
| 0,01 | 0,991 | 0,962 | 7,945 |
| 0,005 | 0,976 | 0,961 | 7,949 |
| đường tròn (@ex:sst-well) | 0,961 | 0,961 | 7,950 |

: Các mức tính bằng eV do chương trình cho ra, với một electron trong giếng $\qty{0.5}{nm}$, $\qty{10}{eV}$. Lưới kết thúc ở hai vách cứng cách điểm giữa $\qty{1}{nm}$. {#tbl:sst-grid}

::: figure fig:sst-grid-error {fig=q2-02-grid-error width=0.8}
Sai số của mức thấp nhất trong giếng của @tbl:sst-grid theo bước lưới, trên các thang lôgarit. Khi mép nhận trọn $\qty{10}{eV}$ (các ô vuông), sai số giảm theo $h$. Khi mép nhận trung bình của hai bên (các chấm), nó giảm theo $h^2$.
:::

Dòng cuối của bảng là phép thử tốt nhất: một phương pháp thứ hai không có điểm gì chung với phương pháp thứ nhất. Đường tròn không biết đến lưới, còn lưới không biết đến hàm tang. Khi cả hai cùng cho $\qty{0.961}{eV}$, bạn có thể tin chương trình với một giếng không vẽ được đường tròn.

::: check chk:sst-matrix
1. Ba giá trị cạnh nhau của một hàm sóng là 0,50; 0,60 và 0,50, với bước $\qty{0.1}{nm}$. Hãy tìm $\psi''$ tại điểm giữa.
2. Một trạng thái có bước sóng $\qty{0.4}{nm}$. Bạn cần bước lưới nào để sai số vào khoảng 1 phần trăm?
3. Chương trình cho biết có 4 mức dưới $\qty{5}{eV}$ và 3 mức dưới $\qty{4}{eV}$. Bạn biết gì về mức số 4?
:::
