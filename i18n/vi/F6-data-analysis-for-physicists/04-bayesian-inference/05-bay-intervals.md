---
title: Khoảng khả tín
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/05-bay-intervals.md
source_hash: "c11ce319"
translator: agent:m1ch08
reviewed_by: ""
---

Hậu nghiệm cho một xác suất với mọi khoảng giá trị của tham số. Vì thế khoảng tự nhiên là khoảng chứa một xác suất đã chọn, chẳng hạn 68 hay 95 phần trăm. Một khoảng chứa xác suất $p$ của hậu nghiệm là một **khoảng khả tín** ở mức $p$. Nhiều khoảng chứa cùng một xác suất, và có hai lựa chọn thông dụng.

## Khoảng trung tâm và khoảng mật độ cao nhất

Khoảng trung tâm để lại $(1 - p)/2$ của hậu nghiệm ở mỗi bên. Hai đầu của nó là các phân vị: với 95 phần trăm, đó là hai điểm mà hậu nghiệm chứa 0,025 và 0,975 ở phía dưới. Với 12 số đếm và tiên nghiệm phẳng, khoảng này chạy từ 6,92 đến 20,96.

Khoảng mật độ cao nhất lấy các giá trị có mật độ lớn nhất trước, cho tới khi chúng chứa $p$. Mọi giá trị bên trong có mật độ cao hơn mọi giá trị bên ngoài. Với một hậu nghiệm chỉ có một đỉnh, đây là khoảng ngắn nhất có xác suất $p$, và mật độ ở hai đầu bằng nhau. Với 12 số đếm, khoảng này chạy từ 6,40 đến 20,19. Độ dài của nó là 13,80, so với 14,04 của khoảng trung tâm. Khoảng trung tâm của hậu nghiệm lệch này giữ những giá trị gần 21 mà bỏ đi những giá trị gần 6,5, vốn có xác suất cao hơn. Với một hậu nghiệm đối xứng, hai khoảng trùng nhau.

Phương thức `HPD` xếp các ô theo mật độ của chúng rồi lấy lần lượt theo thứ tự ấy:

```go file=examples/F6/posterior/posterior.go region=hpd
// HPD returns the interval of highest density that holds the probability p: the cells of the largest
// density, taken in turn until they hold p. For a posterior with one peak the cells touch, and the
// interval is the shortest one with the probability p.
func (g Grid) HPD(p float64) (lo, hi float64) {
    idx := make([]int, len(g.P))
    for i := range idx {
        idx[i] = i
    }
    sort.SliceStable(idx, func(a, b int) bool { return g.P[idx[a]] > g.P[idx[b]] })
    lo, hi = math.Inf(1), math.Inf(-1)
    c := 0.0
    for _, i := range idx {
        lo, hi = math.Min(lo, g.X[i]-g.DX/2), math.Max(hi, g.X[i]+g.DX/2)
        if c += g.P[i] * g.DX; c >= p {
            break
        }
    }
    return lo, hi
}
```

Phép kiểm thử `TestIntervals` kiểm tra cả hai khoảng của 12 số đếm với mật độ gamma. Bạn nên đưa ra khoảng nào? Khoảng trung tâm không đổi khi tham số được đặt tên lại. Hai đầu của nó là các phân vị, và một phân vị đi theo biến như trung vị (@sec:bay-marginal). Khoảng mật độ cao nhất phụ thuộc vào biến, như mốt. Hãy đưa ra khoảng trung tâm khi người khác có thể dùng một biến khác, và khoảng mật độ cao nhất khi độ ngắn của khoảng là điều quan trọng.

## So với khoảng của Chương 2

Khoảng hợp lí của 12 số đếm, từ 8,86 đến 15,81, chứa 68,0 phần trăm hậu nghiệm với tiên nghiệm phẳng (@sec:bay-theorem). Khoảng mật độ cao nhất ở mức 68 phần trăm chính là khoảng ấy, sai không quá 0,01. Điều đó không phải tình cờ. Với tiên nghiệm phẳng, hậu nghiệm là hàm hợp lí được nhân hệ số. Vùng mật độ cao nhất của nó là một vùng mà $L$ nằm trên một mức nào đó, và khoảng hợp lí cũng vậy (@eq:lik-half). Hai khoảng chỉ khác nhau ở mức, và với số đếm này hai mức gần như trùng nhau.

Các con số trùng nhau, nhưng các phát biểu thì không. Khoảng khả tín nói: với 12 số đếm này và tiên nghiệm phẳng, xác suất để $\mu$ nằm giữa 8,86 và 15,81 là 0,68. Khoảng hợp lí nói: các khoảng dựng bằng mức tụt một nửa chứa trung bình thật trong khoảng 68 phần trăm số thí nghiệm. Đó là độ phủ của chúng, nằm giữa 0,62 và 0,75 với các trung bình từ 10 đến 20 (@sec:lik-toys). Phát biểu thứ nhất là một xác suất của $\mu$, cho bộ dữ liệu duy nhất bạn có. Phát biểu thứ hai là một tần suất trên những bộ dữ liệu bạn có thể đã có, với $\mu$ cố định. Thí nghiệm mô phỏng kiểm tra được phát biểu thứ hai. Chỉ phát biểu thứ nhất trả lời câu hỏi của chương này: nên tin gì sau khi có dữ liệu.

## Một tín hiệu gần không

Một máy đếm chờ đợi một phông có trung bình $b = 4.2$ số đếm, biết khá chính xác. Nó tìm một tín hiệu có trung bình $s \ge 0$ chồng lên trên. Số đếm $n$ tuân theo phân bố Poisson với trung bình $s + b$ (@eq:prb-mean-count). Một tiên nghiệm phẳng cho $s \ge 0$ cho hậu nghiệm
$$ p(s \mid n) \propto (s + b)^n e^{-s} , \qquad s \ge 0 . $$ {#eq:bay-signal}
Giới hạn trên 95 phần trăm của $s$ là điểm mà hậu nghiệm chứa 0,95 ở phía dưới. Lấy tích phân từng phần như ở @sec:bay-theorem, xác suất phía trên $s$ trở thành $P(k \le n \mid s + b)/P(k \le n \mid b)$. Tỉ số này bằng 0,05 tại giới hạn.

Giới hạn trên cổ điển hỏi một câu khác. Đó là tín hiệu mà với nó, một số đếm không quá $n$ có xác suất 0,05. Chương 8 dựng giới hạn này và kiểm tra độ phủ của nó. Hai giới hạn với bốn số đếm:

| Số đếm $n$ | Giới hạn trên khả tín của $s$ | Giới hạn trên cổ điển của $s$ |
| --- | --- | --- |
| 0 | 3,00 | không có: $-1.20$ |
| 2 | 4,14 | 2,10 |
| 5 | 6,79 | 6,31 |
| 12 | 15,24 | 15,24 |

Với 12 số đếm, hai giới hạn trùng nhau, vì $P(k \le 12 \mid 4.2)$ gần bằng 1. Hậu nghiệm ấy có mốt ở 7,80 và khoảng mật độ cao nhất ở mức 95 phần trăm từ 2,20 đến 15,98. Nó loại bỏ $s = 0$.

Dưới mức phông, hai giới hạn rẽ hai ngả. Với 2 số đếm, hậu nghiệm có mốt ở $s = 0$. Chỉ 76,3 phần trăm của nó nằm dưới giới hạn cổ điển 2,10, tức một nửa giới hạn khả tín. Với 0 số đếm, quy tắc cổ điển đòi $s + b$ nhỏ hơn 3,00, nên $s$ phải nhỏ hơn $-1.20$, và không còn tín hiệu cho phép nào. Một máy đếm thấy ít phông hơn mức chờ đợi khi đó sẽ loại bỏ mọi tín hiệu, kể cả tín hiệu bằng không. Giới hạn khả tín là 3,00, giống như khi không có phông nào (@sec:bay-priors). Với $n = 0$, thừa số $(s + b)^n$ bằng 1, và hậu nghiệm quên mất $b$. Tiên nghiệm phẳng cho $s$ quyết định các giới hạn này, và @exr:bay-signal-prior thử một tiên nghiệm khác. @fig:bay-intervals vẽ các khoảng.

::: figure fig:bay-intervals {fig=f6-04-intervals width=1}
Các khoảng khả tín. (a) Hậu nghiệm của 12 số đếm với tiên nghiệm phẳng. Thanh trên là khoảng trung tâm ở mức 95 phần trăm, từ 6,92 đến 20,96. Thanh dưới là khoảng mật độ cao nhất, từ 6,40 đến 20,19, có hai đầu nằm ở cùng một độ cao của mật độ (đường chấm chấm). (b) Hậu nghiệm của một tín hiệu $s$ trên phông 4,2 sau 2 số đếm, với tiên nghiệm phẳng cho $s \ge 0$. Mốt của nó ở $s = 0$. Vùng tô đậm, dưới 4,14, chứa 95 phần trăm; giới hạn cổ điển 2,10 (nét đứt) để lại 23,7 phần trăm ở phía trên.
:::

## Khi nào nó thất bại

Một hậu nghiệm có hai đỉnh có vùng mật độ cao nhất gồm hai mảnh. Khi đó `HPD` trả về khoảng từ ô thấp nhất đến ô cao nhất, chứa nhiều hơn $p$. Hãy vẽ hậu nghiệm ra trước khi tin vào bất kì khoảng nào của nó.

Một khoảng khả tín chỉ tốt bằng tiên nghiệm và mô hình của nó. Con số 95 phần trăm của nó là một xác suất khi đã cho cả hai. Nó không hứa rằng trong các thí nghiệm lặp lại, 95 phần trăm các khoảng như thế chứa giá trị thật. Chúng có chứa hay không là câu hỏi về độ phủ, mà thí nghiệm mô phỏng trả lời được cho từng giá trị thật, như Chương 8 làm với các giới hạn.

::: check chk:bay-intervals
1. Một hậu nghiệm là mật độ mũ $e^{-x}$ với $x \ge 0$. Khoảng trung tâm và khoảng mật độ cao nhất của nó ở mức 90 phần trăm là gì?
2. Vì sao khoảng mật độ cao nhất của 12 số đếm ở mức 68 phần trăm trùng với khoảng hợp lí của Chương 2?
3. Một máy đếm có phông 4,2 thấy 0 số đếm. Vì sao giới hạn trên cổ điển của tín hiệu thất bại, và tiên nghiệm phẳng cho gì?
:::
