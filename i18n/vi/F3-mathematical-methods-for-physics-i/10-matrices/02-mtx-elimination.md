---
title: Phép khử
source: content/F3-mathematical-methods-for-physics-i/10-matrices/02-mtx-elimination.md
source_hash: "576e72ce"
translator: agent
reviewed_by: ""
---

Với hai ẩn, bạn rút một ẩn từ phương trình này thế vào phương trình kia là xong. Hãy thử làm như vậy với năm mạch vòng của phần mở đầu, theo thứ tự nào cũng được, và chẳng mấy chốc bạn sẽ viết lại một dòng đã có. Cái bạn cần là một thứ tự cố định cho các bước. Còn bản thân mỗi bước thì bạn đã biết: ở @eq:mtx-two-loop bạn cộng một bội của phương trình này vào phương trình kia, và một ẩn biến mất. Phép khử Gauss lặp lại bước đó cho tới khi mỗi phương trình có ít hơn phương trình ngay trên một ẩn. Sau đó bạn tìm các ẩn từ dưới lên. Trong mục này chúng ta giải ba mạch vòng của @eq:mtx-three-loop bằng tay, và năm mạch vòng bằng một chương trình.

## Biến đổi các hàng

Có ba phép biến đổi làm thay đổi các phương trình của một hệ mà không làm thay đổi nghiệm. Bạn có thể cộng một bội của một phương trình vào một phương trình khác, đổi chỗ hai phương trình, hoặc nhân một phương trình với một số khác không. Mỗi phép biến đổi tác dụng lên một hàng của ma trận $\mathsf{A}$ và lên cùng hàng đó của $\mathbf{b}$. Vì vậy chúng ta viết $\mathbf{b}$ như một cột thêm của $\mathsf{A}$, sau một vạch đứng, và làm việc trên các hàng của ma trận mở rộng này.

Phép khử đưa các phần tử dưới đường chéo về không, mỗi lần một cột. Trong cột $k$, phần tử đường chéo là phần tử trụ. Để đưa phần tử $A_{ik}$ bên dưới nó về không, hãy trừ $A_{ik}/A_{kk}$ lần hàng $k$ khỏi hàng $i$. @fig:mtx-elimination cho thấy hai bước cho ba mạch vòng.

::: figure fig:mtx-elimination {fig=f3-10-elimination width=1}
Phép khử trên ma trận mở rộng của @eq:mtx-system. Mỗi bước cộng một bội của hàng trụ vào một hàng bên dưới nó, và các số không mới có màu nhấn. Sau hai bước, ma trận là ma trận tam giác trên, với các phần tử trụ 4, 4 và 5 trên đường chéo của nó.
:::

::: example ex:mtx-elimination (Ba mạch vòng bằng phép khử)
Giải @eq:mtx-three-loop để tìm các dòng điện vòng của @fig:mtx-three-loop, và tìm các dòng điện trong các bậc thang.

*Ước lượng.* Phần lớn hiệu điện thế của nguồn rơi trên mạch vòng 1, với \qty{4}{kΩ} quanh nó, nên $I_1$ lớn hơn một chút so với $\qty{9}{V}/\qty{4}{kΩ} = \qty{2.2}{mA}$. Mỗi mạch vòng xa nguồn hơn nhận dòng điện nhỏ hơn.

*Bước 1.* Phần tử trụ của cột thứ nhất là 4. Cộng $1/2$ lần hàng 1 vào hàng 2. Hàng 2 trở thành $(0;\ 4;\ -2 \mid 4{,}5)$. Hàng 3 đã có số không ở cột thứ nhất.

*Bước 2.* Phần tử trụ của cột thứ hai bây giờ là 4. Cộng $1/2$ lần hàng 2 mới vào hàng 3. Hàng 3 trở thành $(0;\ 0;\ 5 \mid 2{,}25)$. Bây giờ hệ có dạng tam giác:
$$ 4\,I_1 - 2\,I_2 = 9 , \qquad 4\,I_2 - 2\,I_3 = 4.5 , \qquad 5\,I_3 = 2.25 . $$ {#eq:mtx-triangular}

*Phép thế ngược.* Phương trình cuối cho $I_3 = 0{,}45$. Phương trình giữa cho $I_2 = (4{,}5 + 2 \times 0{,}45)/4 = 1{,}35$, và phương trình đầu cho $I_1 = (9 + 2 \times 1{,}35)/4 = 2{,}925$. Các dòng điện vòng là \qty{2.93}{mA}, \qty{1.35}{mA} và \qty{0.45}{mA}. Bậc thang $R_\mathrm{a}$ mang dòng $I_1 - I_2 = \qty{1.58}{mA}$ và bậc thang $R_\mathrm{b}$ mang dòng $I_2 - I_3 = \qty{0.90}{mA}$.

*Kiểm tra.* Thay các dòng điện trở lại vào hàng thứ hai của @eq:mtx-three-loop: $-2 \times 2{,}925 + 5 \times 1{,}35 - 2 \times 0{,}45 = -5{,}85 + 6{,}75 - 0{,}90 = 0$, như phải thế.
:::

Phép kiểm tra này tốn ít công mà phát hiện được phần lớn các lỗi tính toán. Phần còn lại khi bạn thay nghiệm $\mathbf{x}$ vào gọi là phần dư:
$$ \mathbf{r} = \mathbf{b} - \mathsf{A}\mathbf{x} . $$ {#eq:mtx-residual}
Với nghiệm đúng, phần dư bằng không. Hãy tính phần dư với ma trận $\mathsf{A}$ ban đầu. Một lỗi trong phép khử cũng làm sai ma trận tam giác, nên kiểm tra bằng ma trận đó sẽ không thấy lỗi.

## Phần tử trụ bằng không

Nếu một phần tử trụ bằng không, bước tiếp theo sẽ phải chia cho không. Hãy đổi chỗ hàng của phần tử trụ với một hàng bên dưới có phần tử khác không trong cột đó, rồi làm tiếp. Máy tính cũng đổi chỗ khi phần tử trụ nhỏ, vì chia cho một số nhỏ làm các sai số làm tròn lớn lên. Nó chọn làm phần tử trụ phần tử có độ lớn lớn nhất của cột, trên đường chéo hoặc bên dưới. Cách làm này là chọn trụ một phần.

Nếu mọi phần tử của cột, trên đường chéo và bên dưới nó, đều bằng không, thì không phép đổi chỗ nào giúp được. Khi đó hệ không có một nghiệm duy nhất. @fig:mtx-lines cho thấy ba trường hợp với hai ẩn. Hai đường thẳng cắt nhau tại một điểm, hoặc song song và không bao giờ gặp nhau, hoặc là cùng một đường thẳng. Phép khử cho biết bạn đang gặp trường hợp nào. Với hai đường thẳng song song, hàng cuối trở thành $0 = c$ với $c$ khác không, và không giá trị nào của các ẩn thỏa mãn được. Với hai đường thẳng trùng nhau, hàng cuối trở thành $0 = 0$, không nói thêm điều gì mới.

::: figure fig:mtx-lines {fig=f3-10-lines width=1}
Ba trường hợp của hai phương trình với hai ẩn. (a) Hai đường thẳng cắt nhau, và hệ có một nghiệm. (b) Hai đường thẳng song song: phép khử cho $0 = 1$, và hệ vô nghiệm. (c) Hai phương trình cho cùng một đường thẳng: phép khử cho $0 = 0$, và mỗi điểm của đường thẳng là một nghiệm.
:::

Với ba ẩn, mỗi phương trình là một mặt phẳng trong không gian. Ba mặt phẳng có thể gặp nhau tại một điểm, dọc theo một đường thẳng, hoặc không gặp nhau ở đâu cả. Một mạch gồm các điện trở với một nguồn luôn có một bộ dòng điện duy nhất, nên ở đó nếu phải đổi chỗ thì bao giờ cũng đổi được. @exr:mtx-planes cho thấy các trường hợp khác.

## Giải bằng máy tính

Một chương trình làm đúng các bước đó, với bao nhiêu ẩn cũng được và không biết mệt. Hàm `Solve` của ví dụ `loopcurrents` nhận ma trận dưới dạng một danh sách các hàng và dữ liệu dưới dạng một cột. Nó chép chúng vào một ma trận mở rộng `m`, rồi khử với chọn trụ một phần và thực hiện phép thế ngược:

```go file=examples/F3/loopcurrents/loopcurrents.go region=solve
for k := 0; k < n; k++ {
    p := k // the row with the largest entry in column k
    for i := k + 1; i < n; i++ {
        if math.Abs(m[i][k]) > math.Abs(m[p][k]) {
            p = i
        }
    }
    if m[p][k] == 0 {
        return nil, ErrSingular
    }
    m[k], m[p] = m[p], m[k]
    for i := k + 1; i < n; i++ { // clear column k below the pivot
        f := m[i][k] / m[k][k]
        for j := k; j <= n; j++ {
            m[i][j] -= f * m[k][j]
        }
    }
}
x := make([]float64, n)
for i := n - 1; i >= 0; i-- { // back substitution, from the last row up
    s := m[i][n]
    for j := i + 1; j < n; j++ {
        s -= m[i][j] * x[j]
    }
    x[i] = s / m[i][i]
}
```

Với năm mạch vòng của @eq:mtx-opening-system, `Solve` cho các dòng điện vòng \qty{3.589}{mA}, \qty{2.459}{mA}, \qty{4.406}{mA}, \qty{4.593}{mA} và \qty{6.409}{mA}. Phần dư của @eq:mtx-residual nhỏ hơn $10^{-14}$ ở mỗi hàng, cỡ của các sai số làm tròn. Vậy là bạn đã biết đồng hồ vạn năng phải chỉ bao nhiêu. Dòng điện trong mỗi điện trở là một dòng điện vòng hoặc hiệu của hai dòng điện vòng. Nguồn mang dòng $I_5 = \qty{6.41}{mA}$, và $R_8$ mang dòng $I_3 - I_4 = \qty{-0.19}{mA}$. Dấu trừ cho biết dòng điện này chạy từ mạch vòng 4 sang mạch vòng 3, ngược chiều mũi tên của mạch vòng 3. Đó là các giá trị trong @fig:mtx-opening b. Một thư viện như Gonum cho Go làm cùng công việc đó trong một lần gọi, và xử lí các hệ lớn cẩn thận hơn.

Phép khử mất bao lâu? Để khử cột thứ nhất của một ma trận cỡ $n$ × $n$, bạn thay đổi khoảng $n^2$ phần tử. Tới mỗi cột sau, khối còn lại nhỏ hơn, và cộng qua mọi cột ta được khoảng $n^3/3$ phép nhân. Một hệ 1000 ẩn cần khoảng $3 \times 10^8$ phép nhân, chưa tới một giây trên một máy tính xách tay. Một ma trận có nhiều số không cần ít hơn nhiều. Trong một mạch hình thang dài kiểu @fig:mtx-three-loop, mỗi hàng có nhiều nhất ba phần tử khác không, và phép khử cần khoảng $3n$ bước.

::: check chk:mtx-elimination
1. Giải hệ $x + 2y = 5$, $3x + 4y = 6$ bằng phép khử, và kiểm tra bằng cách thay nghiệm trở lại.
2. Phần tử trụ đầu tiên của một hệ bằng không. Bạn làm gì?
3. Phép khử trên hai phương trình cho hàng cuối $(0,\ 0 \mid 0)$. Hệ có bao nhiêu nghiệm?
:::
