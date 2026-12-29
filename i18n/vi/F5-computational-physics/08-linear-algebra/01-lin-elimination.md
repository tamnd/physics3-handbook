---
title: Phép khử và chọn phần tử trụ
source: content/F5-computational-physics/08-linear-algebra/01-lin-elimination.md
source_hash: "e944e116"
translator: agent
reviewed_by: ""
---

Tập F3 đã giải hệ tuyến tính bằng phép khử Gauss (@sec:mtx-elimination). Ở cột $k$, phần tử trên đường chéo là *phần tử trụ*. Với mỗi hàng $i$ nằm dưới nó, ta lấy *hệ số nhân* $l_{ik} = a_{ik}/a_{kk}$ rồi trừ hàng $i$ đi $l_{ik}$ lần hàng $k$. Việc đó khử phần tử nằm dưới phần tử trụ. Sau $N - 1$ cột, ma trận thành tam giác trên, và phép thế ngược tìm các ẩn từ ẩn cuối ngược lên. Mục này hỏi điều gì hỏng khi phép tính chỉ giữ một số chữ số cố định, và phương pháp tốn bao nhiêu công.

## Phần tử trụ bằng 0

Phần tử trụ có thể bằng 0 ngay cả khi hệ có đúng một nghiệm.

::: example ex:lin-zero-pivot (Phần tử trụ bằng 0)
Giải hệ
$$ x + y + z = 6, \qquad x + y + 2z = 9, \qquad x + 2y + 2z = 11 . $$ {#eq:lin-zero-pivot}

*Bước 1.* Phần tử trụ thứ nhất bằng 1. Lấy hàng 2 và hàng 3 trừ đi hàng 1. Ma trận mở rộng trở thành
$$ \left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 0 & 1 & 3 \\ 0 & 1 & 1 & 5 \end{array}\right) . $$
*Bước 2.* Phần tử trụ thứ hai, ở hàng 2 cột 2, bằng 0. Không bội nào của hàng 2 khử được số 1 nằm dưới nó. Ta đổi chỗ hàng 2 và hàng 3. Lúc này ma trận đã là tam giác trên, với các phần tử trụ 1, 1 và 1.

*Thế ngược.* Hàng 3 cho $z = 3$. Hàng 2 cho $y = 5 - z = 2$, và hàng 1 cho $x = 6 - y - z = 1$.

*Kiểm tra.* Phương trình thứ hai cho $1 + 2 + 6 = 9$, phương trình thứ ba cho $1 + 4 + 6 = 11$.

*Bằng máy tính.* `SolveNoPivot` khử mà không đổi hàng và dừng lại ở số 0. `Solve` đổi hàng và tìm ra đáp số:

```go file=examples/F5/linsolve/linsolve_test.go region=zeropivot
// A zero pivot after the first step: without row exchanges the elimination stops, with them it goes on.
func Example_zeroPivot() {
    a := [][]float64{{1, 1, 1}, {1, 1, 2}, {1, 2, 2}}
    b := []float64{6, 9, 11}
    _, err := SolveNoPivot(a, b)
    fmt.Println("no exchanges:", err)
    x, _ := Solve(a, b)
    fmt.Println("partial pivoting:", x)
    // Output:
    // no exchanges: linsolve: zero pivot, the matrix is singular
    // partial pivoting: [1 2 3]
}
```
:::

Phần tử trụ bằng 0 chỉ là chuyện tình cờ của thứ tự các phương trình. Định thức của ma trận trong @eq:lin-zero-pivot bằng $-1$, khác 0, nên hệ có đúng một nghiệm. Nếu viết theo thứ tự 1, 3, 2 thì không cần đổi hàng lần nào.

## Phần tử trụ quá nhỏ

Phần tử trụ khác 0 nhưng rất nhỏ còn tệ hơn, vì không có gì chặn phép khử lại. Để thấy vì sao, hãy làm phép tính với ba chữ số có nghĩa, làm tròn sau mỗi phép toán. Giải hệ
$$ 0.0001\,x + y = 1, \qquad x + y = 2 . $$ {#eq:lin-tiny-pivot}
Nghiệm đúng là $x = 1/0{,}9999 = 1{,}0001$ và $y = 0{,}9998/0{,}9999 = 0{,}9999$. Lấy ba chữ số thì cả hai đều bằng 1,00.

*Không đổi hàng.* Phần tử trụ là 0,0001, nên hệ số nhân là $l = 1/0{,}0001 = 10\,000$. Lấy hàng 2 trừ đi $10\,000$ lần hàng 1:

- hệ số của $y$ thành $1 - 10\,000 = -9999$, làm tròn thành $-1{,}00 \times 10^4$;
- vế phải thành $2 - 10\,000 = -9998$, cũng làm tròn thành $-1{,}00 \times 10^4$.

Vậy $y = 1{,}00$. Sau đó hàng 1 cho $x = (1 - y)/0{,}0001 = 0$. Giá trị của $y$ đúng, nhưng $x$ sai ở mọi chữ số.

*Có đổi hàng.* Lấy $x + y = 2$ làm hàng thứ nhất, vì phần tử của nó ở cột thứ nhất lớn hơn. Lúc này hệ số nhân là $l = 0{,}0001$. Hàng 2 trở thành

- hệ số của $y$: $1 - 0{,}0001 = 0{,}9999$, làm tròn thành 1,00;
- vế phải: $1 - 0{,}0002 = 0{,}9998$, làm tròn thành 1,00.

Vậy $y = 1{,}00$, rồi $x = 2 - y = 1{,}00$. Cả hai đều đúng đến ba chữ số.

Khi không đổi hàng thì điều gì đã hỏng? Hệ số nhân $10\,000$ làm hàng 1 lớn đến mức các số của hàng 2, số 1 và số 2, rơi xuống dưới chữ số cuối cùng được giữ lại. Chúng bị mất. Khi đó đáp số là nghiệm của một hệ không còn chứa hàng 2 nữa. Khi có đổi hàng, hệ số nhân nhỏ, và hàng 2 được giữ nguyên vẹn.

Một số `float64` giữ khoảng 16 chữ số chứ không phải 3, nên cùng lỗi ấy cần một phần tử trụ nhỏ hơn. Với $10^{-20}$ thay cho 0,0001, phép khử không đổi hàng lại cho $x = 0$:

```go file=examples/F5/linsolve/linsolve_test.go region=smallpivot
// A tiny pivot: the multiplier 1e20 swamps the second row, and x comes out 0 instead of 1.
func Example_smallPivot() {
    a := [][]float64{{1e-20, 1}, {1, 1}}
    b := []float64{1, 2}
    x, _ := SolveNoPivot(a, b)
    fmt.Println("no exchanges:     x =", x[0], " y =", x[1])
    x, _ = Solve(a, b)
    fmt.Println("partial pivoting: x =", x[0], " y =", x[1])
    // Output:
    // no exchanges:     x = 0  y = 1
    // partial pivoting: x = 1  y = 1
}
```

## Chọn phần tử trội theo cột

Cách chữa là **chọn phần tử trội theo cột**. Trước khi khử cột $k$, ta xem các phần tử của cột ấy, từ đường chéo trở xuống. Hàng nào có phần tử lớn nhất về độ lớn thì đưa lên vị trí của phần tử trụ. Khi đó mọi hệ số nhân đều có $\lvert l_{ik} \rvert \le 1$, và không hàng nào bị nhân lên to ra trước khi đem trừ. Đây là phép khử trong `Solve` và `SolveNoPivot`:

```go file=examples/F5/linsolve/linsolve.go region=elim
// Solve returns the solution of A x = b by Gaussian elimination with partial pivoting. A and b are not changed.
func Solve(a [][]float64, b []float64) ([]float64, error) {
    return eliminate(a, b, true)
}

// SolveNoPivot does the same without row exchanges: it fails at a zero pivot and goes on through a tiny one.
func SolveNoPivot(a [][]float64, b []float64) ([]float64, error) {
    return eliminate(a, b, false)
}

func eliminate(a [][]float64, b []float64, pivot bool) ([]float64, error) {
    n := len(b)
    m, x := clone(a), append([]float64(nil), b...)
    for k := 0; k < n; k++ {
        if pivot { // bring up the row with the largest |m[i][k]| on or below the diagonal
            p := k
            for i := k + 1; i < n; i++ {
                if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
                    p = i
                }
            }
            m[k], m[p] = m[p], m[k]
            x[k], x[p] = x[p], x[k]
        }
        if m[k][k] == 0 {
            return nil, ErrSingular
        }
        for i := k + 1; i < n; i++ { // subtract l times row k from row i
            l := m[i][k] / m[k][k]
            for j := k; j < n; j++ {
                m[i][j] -= l * m[k][j]
            }
            x[i] -= l * x[k]
        }
    }
    for i := n - 1; i >= 0; i-- { // back substitution
        s := x[i]
        for j := i + 1; j < n; j++ {
            s -= m[i][j] * x[j]
        }
        x[i] = s / m[i][i]
    }
    return x, nil
}
```

Vì mọi $\lvert l_{ik} \rvert \le 1$, một bước khử chỉ có thể làm phần tử lớn nhất của ma trận tăng gấp đôi là cùng. Vậy sau $N - 1$ bước, các phần tử lớn nhất cũng chỉ gấp $2^{N-1}$ lần lúc đầu. Wilkinson đã chứng minh cận này và chỉ ra rằng có ma trận đạt đúng cận [@wilkinson1961]. Những ma trận như thế rất hiếm, và trong thực tế độ tăng vẫn nhỏ [@trefethen1997].

Có những ma trận hoàn toàn không cần đổi hàng. Một ma trận gọi là *chéo trội* nếu ở mỗi cột, phần tử trên đường chéo lớn ít nhất bằng tổng độ lớn của các phần tử còn lại. Khi đó phần tử trên đường chéo đã là lớn nhất trong cột của nó, và vẫn lớn nhất ở mọi bước [@golub2013]. Ma trận $\mathsf{B}$ của lưới điện thuộc loại này. Mỗi phần tử ngoài đường chéo bằng $-1/x_{ij}$, còn mỗi phần tử trên đường chéo bằng tổng các $1/x_{ij}$ ấy trong cột của nó. Vì thế với lưới điện, `Solve` không đổi hàng nào.

## Cái giá

Ta đếm số phép tính. Khử cột $k$ làm thay đổi khối các hàng và cột nằm dưới và bên phải phần tử trụ, gồm $(N - k) \times (N - k)$ phần tử. Mỗi thay đổi là một phép nhân và một phép trừ. Cộng trên mọi cột, ta được
$$ 2\sum_{k=1}^{N-1} (N - k)^2 = 2\sum_{m=1}^{N-1} m^2 \approx \frac{2N^3}{3} $$ {#eq:lin-cost}
phép tính, phép nhân và phép trừ đếm riêng [@golub2013]. Vế phải và các hệ số nhân chỉ thêm khoảng $N^2$ phép tính nữa. Phép thế ngược mất khoảng $N^2$ phép tính: hàng $i$ cần một phép nhân và một phép trừ cho mỗi ẩn đứng sau nó.

Vậy khi $N$ lớn, khối lượng công việc tăng theo $N^3$, và nhân đôi $N$ thì công việc tăng 8 lần. @fig:lin-time cho thời gian chạy `Solve` trên các ma trận ngẫu nhiên từ $N = 25$ đến $N = 3200$, trên một lõi của một máy chủ nhỏ. Mỗi thời gian là thời gian ngắn nhất trong năm lần chạy. Một đường thẳng trên đồ thị log-log nghĩa là một luật lũy thừa, và hệ số góc của nó là số mũ.

::: figure fig:lin-time {fig=f5-08-time width=1}
Thời gian chạy `Solve` trên các ma trận ngẫu nhiên cỡ $N$, trên một lõi của một máy chủ ảo dùng bộ xử lí AMD EPYC (ngày 29 tháng 12 năm 2026, Go 1.27). Mỗi điểm là thời gian ngắn nhất trong năm lần chạy. (a) Thời gian theo $N$, cả hai thang đều logarit. Đường thẳng khớp với các điểm có $N \ge 400$, hệ số góc 3,1. (b) Tốc độ, tức $2N^3/3$ phép tính chia cho thời gian. Tốc độ tăng đến 1,44 tỉ phép tính mỗi giây ở $N = 200$ rồi giảm còn 0,90 tỉ ở $N = 3200$.
:::

Phép khớp chỉ dùng các điểm có $N \ge 400$, và hệ số góc của nó là 3,1. Các cỡ nhỏ được cố ý bỏ ra, vì hai lí do. Thứ nhất, một lần giải nhỏ còn phải trả cho lời gọi hàm, cho việc chép ma trận và cho việc dựng các vòng lặp. Các chi phí ấy không tăng theo $N^3$. Thứ hai, một ma trận cỡ đến $N = 200$, tức 320 kB số liệu, vừa trong bộ nhớ nhanh 512 kB nằm sát lõi, gọi là *bộ nhớ đệm*. Hình (b) cho thấy hiệu ứng này. Tốc độ cao nhất với các ma trận vừa bộ nhớ đệm. Các ma trận lớn hơn tràn sang những tầng bộ nhớ đệm chậm hơn rồi sang bộ nhớ chính, và mỗi bước phải chờ số liệu của nó. Chính sự sụt giảm đó làm hệ số góc của các cỡ lớn hơi lớn hơn 3.

Biết thời gian của một cỡ, ta dự đoán được cỡ khác. Với $N = 800$, `Solve` mất 0,32 s. Nhân đôi $N$ làm công việc tăng 8 lần, nên $N = 1600$ sẽ mất khoảng 2,5 s, và thực tế nó mất 2,9 s, chậm đi vì bộ nhớ đệm. Lưới điện 13 ẩn chỉ mất vài micrô giây. Một lần giải dày đặc cho lưới châu Âu 13 659 nút, với tốc độ ở $N = 3200$, sẽ mất $2 \times 13\,659^3/3 / (0{,}9 \times 10^9) \approx 1900$ s, hơn nửa giờ.

Ma trận của lưới điện không dày đặc. Mỗi nút chỉ có vài nút kề, nên phần lớn phần tử của $\mathsf{B}$ bằng 0. @fig:lin-elim cho thấy 13 hàng của lưới. Trong 169 phần tử, chỉ 49 phần tử khác 0. Phép khử lấp vào một số chỗ đang bằng 0. Khi lấy hàng $i$ trừ đi một bội của hàng $k$, mọi phần tử khác 0 của hàng $k$ đều rơi vào hàng $i$. Khử theo thứ tự số hiệu nút thì các thừa số có 44 phần tử mới. Khử trước các nút có ít nút kề nhất thì chỉ có 8 phần tử mới xuất hiện. Các chương trình giải hệ thưa cỡ lớn chọn một thứ tự như thế và chỉ lưu các phần tử khác 0 [@golub2013]. Chúng giải những lưới hàng nghìn nút nhanh hơn rất nhiều so với con số của phép đếm dày đặc.

::: figure fig:lin-elim {fig=f5-08-elim width=1}
Các phần tử khác 0 của ma trận $\mathsf{B}$ của lưới 14 nút, với nút 1 được cố định (các hàng và cột ứng với nút 2 đến 14). Mỗi ô vuông sẫm là một phần tử khác 0. (a) Chính $\mathsf{B}$: 49 trong 169 phần tử. (b) Các thừa số tam giác của phép khử theo thứ tự số hiệu nút. 44 ô vuông màu nhấn là những chỗ bằng 0 bị phép khử lấp vào. (c) Cũng như thế sau khi sắp lại các nút để nút có ít nút kề nhất đứng trước: chỉ 8 phần tử bị lấp.
:::

::: check chk:lin-elimination
1. Một hệ có phần tử trụ $10^{-12}$ ở cột thứ nhất, và phần tử lớn nhất nằm dưới nó bằng 3. Phép chọn phần tử trội theo cột sẽ làm gì?
2. Với $N = 100$, phép khử cần bao nhiêu phép tính, và phép thế ngược cần bao nhiêu?
3. `Solve` mất 0,037 s với $N = 400$. Hãy ước lượng thời gian với $N = 1600$.
:::
