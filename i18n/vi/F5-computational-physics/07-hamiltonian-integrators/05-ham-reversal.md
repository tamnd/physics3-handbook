---
title: Đảo ngược thời gian
source: content/F5-computational-physics/07-hamiltonian-integrators/05-ham-reversal.md
source_hash: "bfe8c9d8"
translator: agent
reviewed_by: ""
---

Hãy quay phim một con lắc đang dao động rồi chiếu ngược đoạn phim. Chuyển động ta thấy vẫn tuân theo đúng định luật của chuyển động đã được quay. Các phương trình Newton không đổi khi $t$ thành $-t$ và $p$ thành $-p$. Vì thế một trạng thái được đảo chiều động lượng sẽ đi ngược lại đúng đường cũ. Một phương pháp cũng có thể có tính chất này, và một chương trình xây trên nó có thể được kiểm tra bằng cách cho chạy ngược.

## Cho phương pháp nhảy cóc chạy ngược

@sec:ham-leapfrog đã nói rằng một bước nhảy cóc với $-h$ hoàn tác một bước với $h$. Sau đây là phép kiểm tra, từng giai đoạn một. Xuất phát từ $(q_{n+1}, p_{n+1})$, điểm cuối của một bước, và đi một bước có độ dài $-h$:

- Nửa cú hích đầu cho $p_{n+1} - \tfrac{h}{2}\,a(q_{n+1})$. Theo dòng cuối của @eq:ham-leapfrog, đây chính là $p_{n+1/2}$.
- Bước trôi cho $q_{n+1} - h\,p_{n+1/2}$. Theo dòng giữa, đây là $q_n$.
- Nửa cú hích thứ hai cho $p_{n+1/2} - \tfrac{h}{2}\,a(q_n)$. Theo dòng đầu, đây là $p_n$.

Mỗi giai đoạn hoàn tác một giai đoạn của bước tới, theo thứ tự ngược lại. Điều này đúng vì bước đọc từ đầu nào cũng như nhau. Một bước với $-h$ tương đương với ba việc lần lượt: đảo chiều động lượng, đi một bước với $h$, rồi lại đảo chiều động lượng. Một phương pháp có tính chất này được gọi là *khả nghịch theo thời gian*.

Phương pháp Euler không qua được phép thử này. Một bước tới từ $(q, p)$ dùng các hệ số góc ở đầu bước. Một bước lui từ điểm cuối dùng các hệ số góc ở điểm cuối, và chúng khác nhau. Trên dao động tử, bước tới nhân biên độ với $\sqrt{1 + h^2}$, và bước lui cũng vậy. Một bước tới và một bước lui để lại trạng thái xa gốc toạ độ gấp $1 + h^2$ lần.

RK4 cũng không qua được, dù sai lệch nhỏ hơn. Trên dao động tử, một bước với $h$ nhân biên độ phức với $R(ih)$, và một bước với $-h$ nhân với $R(-ih)$. Vì $R$ có các hệ số thực nên $R(-ih)$ là liên hợp phức của $R(ih)$. Tích của chúng là $|R(ih)|^2 = 1 - h^6/72 + h^8/576$, thừa số của @sec:ham-energy. Một lần chạy tới rồi chạy lui làm biên độ co lại theo thừa số này sau mỗi cặp bước.

::: example ex:ham-back (Một bước tới và một bước lui)
Đi một bước nhảy cóc và một bước RK4 trên dao động tử từ $(1, 0)$ với $h = 0{,}5$, rồi một bước với $h = -0{,}5$. Mỗi phương pháp dừng ở đâu?

*Tính tay.* Theo @eq:ham-leapfrog-matrix, bước nhảy cóc tới dừng ở $(0{,}875, -0{,}46875)$. Bây giờ đi bước lui:

- nửa cú hích cho $-0{,}46875 + 0{,}25 \times 0{,}875 = -0{,}25$;
- bước trôi cho $0{,}875 - 0{,}5 \times (-0{,}25) = 1$;
- nửa cú hích cho $-0{,}25 + 0{,}25 \times 1 = 0$.

Phương pháp nhảy cóc đã về lại $(1, 0)$. Với RK4, $|R(0{,}5i)|^2 = 1 - 0{,}015625/72 + 0{,}00390625/576 = 0{,}999790$. RK4 dừng ở $(0{,}999790, 0)$, còn cách điểm xuất phát $2{,}10 \times 10^{-4}$.

*Tính bằng máy.* Bài kiểm tra `Example_reversal` dưới đây làm điều tương tự cho con lắc, qua nhiều bước.

*Kiểm tra.* Hàng của phương pháp nhảy cóc với $h = 0{,}2$ và $T = 10$ dừng cách điểm xuất phát $1{,}4 \times 10^{-15}$, cỡ sai số làm tròn của vài số gần 1,5.
:::

## Phép kiểm tra một chương trình khả nghịch

Phép kiểm tra phát biểu rất gọn. Cho chương trình chạy tới $n$ bước. Sau đó cho nó chạy lui $n$ bước với $-h$, hoặc với các động lượng đã đảo chiều. Một phương pháp khả nghịch phải dừng đúng nơi nó bắt đầu, sai khác sai số làm tròn. Bài kiểm tra cho con lắc chạy từ góc 90 độ ở trạng thái nghỉ tới thời điểm $T$ rồi chạy về, bằng cả hai phương pháp. Nó in ra trạng thái cuối trừ đi trạng thái đầu:

```go file=examples/F5/verlet/reversal_test.go region=reversal
```go file=examples/F5/verlet/reversal_test.go region=reversal
func Example_reversal() {
    pend := func(t float64, y, dy []float64) {
        dy[0], dy[1] = y[1], -math.Sin(y[0])
    }
    fmt.Println("the pendulum from 90 degrees at rest, run to T and back")
    fmt.Println("   h       T   leapfrog: q - pi/2        p     RK4: q - pi/2        p")
    for _, h := range []float64{0.2, 0.1} {
        for _, T := range []float64{10, 100, 1000} {
            n := int(math.Round(T / h))
            q, p := []float64{math.Pi / 2}, []float64{0}
            y := []float64{math.Pi / 2, 0}
            for k := 0; k < n; k++ {
                Leapfrog(Pendulum, q, p, h)
                y = rk4.Step(pend, 0, y, h)
            }
            for k := 0; k < n; k++ {
                Leapfrog(Pendulum, q, p, -h)
                y = rk4.Step(pend, 0, y, -h)
            }
            fmt.Printf("%4.1f  %6.0f   %15.1e  %9.1e   %15.3e  %9.3e\n",
                h, T, q[0]-math.Pi/2, p[0], y[0]-math.Pi/2, y[1])
        }
    }
    // Output:
    // the pendulum from 90 degrees at rest, run to T and back
    //    h       T   leapfrog: q - pi/2        p     RK4: q - pi/2        p
    //  0.2      10           1.1e-15   -8.7e-16        -5.422e-05  6.850e-05
    //  0.2     100           5.6e-15   -8.4e-14        -5.179e-04  5.734e-03
    //  0.2    1000           8.9e-16   -5.9e-13        -1.676e-01  5.689e-01
    //  0.1      10          -1.1e-15    1.1e-15        -1.712e-06  2.162e-06
    //  0.1     100          -7.3e-15    6.2e-14        -1.585e-05  1.811e-04
    //  0.1    1000           2.6e-14   -6.2e-12        -3.220e-04  1.810e-02
}
```
```

Ở mọi hàng, phương pháp nhảy cóc quay về cách điểm đầu không quá $6{,}2 \times 10^{-12}$. Phần còn lại là sai số làm tròn, mà không bước nào hoàn tác được, vì mỗi lần làm tròn đều làm mất một chút của con số. RK4 quay về thiếu. Tại $T = 10$, sai số của nó giảm 32 lần khi $h$ giảm một nửa. Mỗi cặp bước, một tới và một lui, để lại một sai số cỡ $h^6$, giống thừa số $1 - h^6/72$ ở trên. Có $T/h$ cặp bước, nên sai số tỉ lệ với $Th^5$, và $2^5 = 32$. Sai số về $p$ của nó tăng khoảng 100 lần từ $T = 100$ đến $T = 1000$. Năng lượng của RK4 trôi tỉ lệ với $T$, và chu kì của con lắc phụ thuộc vào năng lượng của nó. Vì thế pha tụt lại ngày càng nhanh. @fig:ham-reversal cho thấy toàn bộ xu hướng ấy.

::: figure fig:ham-reversal {fig=f5-07-reversal width=0.7}
Con lắc thả từ góc 90 độ ở trạng thái nghỉ, chạy tới thời điểm $T$ rồi chạy về. Khoảng cách $d$ từ điểm cuối tới điểm đầu trong mặt phẳng của $q$ và $p$ được vẽ theo $T$ trên các trục logarit. Phương pháp nhảy cóc màu đen và RK4 màu nhấn, mỗi phương pháp với bước $h = 0{,}2$ (nét liền) và $h = 0{,}1$ (nét đứt). Phương pháp nhảy cóc luôn ở dưới $10^{-11}$, ở mức của sai số làm tròn. RK4 trượt khỏi điểm đầu một khoảng tăng theo $T$ và giảm khoảng 32 lần khi $h$ giảm một nửa.
:::

Phép kiểm tra này bắt được những lỗi mà năng lượng bỏ sót. Một lực tính sai thời điểm sẽ phá vỡ tính đối xứng của bước. Một độ dài bước chọn theo trạng thái ở đầu bước cũng vậy, đó là chủ đề của @sec:ham-orbits. Năng lượng của một lần chạy như thế vẫn có thể trông ổn trong một thời gian. Việc quay về điểm đầu thì không thể.

Việc quay về chỉ tốt đến mức sai số làm tròn cho phép, và con lắc là một hệ dễ chịu với sai số làm tròn. Hai con lắc bắt đầu hơi lệch nhau thì rời xa nhau chậm. Trong một chất khí gồm nhiều nguyên tử, hai trạng thái gần nhau tách ra nhanh theo hàm mũ. Khi đó một sai số làm tròn $10^{-16}$ bị khuếch đại lên rất nhiều lần trước khi lần chạy quay về, và chất khí không trở lại trạng thái đầu. Levesque và Verlet đã làm cho phương pháp nhảy cóc khả nghịch tuyệt đối bằng cách tính toán trên số nguyên [@levesque1993]. Chất khí gồm các nguyên tử của họ quay về trạng thái đầu đúng đến từng bit.

::: check chk:ham-reversal
1. Một bước nhảy cóc trên dao động tử với $h = 1$ từ $(1, 0)$ dừng ở $(0{,}5, -0{,}75)$. Hãy tính tay bước lui.
2. Một lần chạy RK4 tới rồi lui trên dao động tử gồm 1000 cặp bước với $h = 0{,}5$. Biên độ co lại bao nhiêu lần?
3. Vì sao phương pháp nhảy cóc không quay về chính xác, ngay cả với các bước $-h$?
:::
