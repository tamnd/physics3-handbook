---
title: Ba kiểu đồng dạng
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/01-smy-similarity.md
source_hash: "f08def85"
translator: agent:f1
reviewed_by: ""
---

Một mô hình chỉ có ích nếu nó chuyển động giống vật có kích thước thật. Ba điều kiện làm cho nó như vậy, và mỗi điều kiện mạnh hơn điều kiện trước nó (@fig:smy-similarity).

::: figure fig:smy-similarity {fig=f1-06-similarity width=1}
Ba kiểu đồng dạng của một vật và mô hình của nó. Hình học: cùng hình dạng. Động học: cùng kiểu dòng chảy. Động lực học: các lực theo một tỉ số và theo cùng các hướng. Không theo tỉ lệ.
:::

- *Đồng dạng hình học.* Mỗi độ dài của mô hình bằng độ dài tương ứng của vật chia cho một số $\lambda$, hệ số tỉ lệ: $L_\text{m} = L/\lambda$. Các góc như nhau. Khi đó mỗi diện tích của mô hình nhỏ hơn $\lambda^{2}$ lần, và mỗi thể tích nhỏ hơn $\lambda^{3}$ lần.
- *Đồng dạng động học.* Tại các điểm ở cùng một vị trí trên hai vật, vận tốc của hai dòng chảy có cùng hướng, và độ lớn của chúng có một tỉ số. Các đường dòng có cùng hình dạng.
- *Đồng dạng động lực học.* Tại các điểm ở cùng một vị trí, các lực có cùng hướng, và độ lớn của chúng có một tỉ số.

Đồng dạng hình học là một điều kiện về hình dạng, và người làm mô hình thỏa mãn nó. Đồng dạng động học và đồng dạng động lực học là các điều kiện về dòng chảy, và các nhóm của Chương 5 cho chúng.

## Định luật đồng dạng

::: theorem thm:smy-similarity (Định luật đồng dạng)
Lấy một vật và một mô hình của nó có cùng hình dạng. Giả sử một đại lượng $Q$ của vật tuân theo một định luật giữa các nhóm $\Pi_0, \Pi_1, \dots, \Pi_k$, với $Q$ chỉ có trong $\Pi_0$, và danh sách của định luật là đầy đủ. Nếu mô hình có cùng các giá trị của $\Pi_1, \dots, \Pi_k$ như vật, thì nó có cùng giá trị của $\Pi_0$.
:::

Chứng minh chỉ có một dòng. Theo định lí pi, $\Pi_0 = f(\Pi_1, \dots, \Pi_k, s_1, s_2, \dots)$, trong đó các tỉ số $s_1, s_2, \dots$ của các độ dài của vật xác định hình dạng của nó. Các tỉ số này như nhau đối với mô hình, và $\Pi_1$ đến $\Pi_k$ cũng vậy. Vậy $f$ có cùng các đối số và cùng giá trị.

Một mô hình và một vật có cùng hình dạng và cùng giá trị của mọi nhóm độc lập thì có **đồng dạng vật lí**. Khi đó một phép thử trên mô hình đo $f$ tại đúng một điểm mà vật cần, và không ai cần biết $f$ ở chỗ nào khác. Đó là lí do các phép thử trên mô hình có hiệu quả.

Với một vật chuyển động trong một chất lưu, lực có nhóm $F/(\rho v^{2} L^{2})$. Khi có đồng dạng vật lí, nhóm này có cùng giá trị đối với mô hình và vật, nên
$$ \frac{F}{F_\text{m}} = \frac{\rho}{\rho_\text{m}} \left(\frac{v}{v_\text{m}}\right)^{2} \lambda^{2} , \qquad \frac{P}{P_\text{m}} = \frac{\rho}{\rho_\text{m}} \left(\frac{v}{v_\text{m}}\right)^{3} \lambda^{2} . $$ {#eq:smy-force-ratio}
Tỉ số thứ hai dành cho công suất $P = Fv$. Các tỉ số chỉ đúng khi các nhóm như nhau, và các mục tiếp theo tìm tốc độ $v_\text{m}$ làm cho chúng như nhau.

::: example ex:smy-fans (Hai quạt cùng hình dạng)
Một quạt có đường kính $D = \qty{0.30}{m}$ quay 20 vòng mỗi giây, $N = 20$, trong không khí. Nó đẩy đi $Q = \qty{0.50}{m^3/s}$ không khí và truyền cho không khí công suất $P = \qty{40}{W}$. Một quạt cùng hình dạng, với $D = \qty{0.60}{m}$, quay 15 vòng mỗi giây trong cùng không khí và thổi vào một ống dẫn cùng hình dạng, lớn gấp đôi. Tìm lưu lượng và công suất của nó.

*Các nhóm.* Lấy danh sách $Q$, $P$, $N$, $D$, $\rho$. Hạng của nó là 3, nên nó có hai nhóm, $Q/(N D^{3})$ và $P/(\rho N^{3} D^{5})$. Không nhóm nào có một đại lượng mà ta có thể chọn, nên mỗi nhóm là một hằng số đối với hình dạng này.

*Điều kiện.* Độ nhớt không có trong danh sách. Điều đó đúng khi $\mathrm{Re}$ của dòng chảy qua các cánh quạt lớn, như @sec:smy-reynolds cho thấy. Ở đây đầu cánh quạt chuyển động với tốc độ $\pi N D = \qty{18.8}{m/s}$, và $\mathrm{Re}$ lớn.

*Lưu lượng.* $Q_2 = Q (N_2/N)(D_2/D)^{3} = 0.50 \times 0.75 \times 8 = \qty{3.0}{m^3/s}$.

*Công suất.* $P_2 = P (N_2/N)^{3}(D_2/D)^{5} = 40 \times 0.75^{3} \times 32 = \qty{540}{W}$.

*Kiểm tra.* Tốc độ của không khí tại mỗi điểm theo tỉ số của tốc độ các đầu cánh, $1.5$, và diện tích lớn hơn 4 lần. Vậy lưu lượng lớn hơn $1.5 \times 4 = 6$ lần, và công suất, theo $\rho v^{3} D^{2}$, lớn hơn $1.5^{3} \times 4 = 13.5$ lần.
:::

::: check chk:smy-similarity
1. Một mô hình ô tô có $\lambda = 4$. Tìm tỉ số các diện tích chính diện và tỉ số các thể tích của ô tô và mô hình.
2. Một mô hình với $\lambda = 10$ chuyển động trong cùng chất lưu với vật của nó, với tốc độ gấp 3 lần tốc độ của vật, với cùng giá trị của mọi nhóm. Lực tác dụng lên mô hình là 2,0 N. Tìm lực tác dụng lên vật.
3. Một mô hình có hình dạng của vật. Vì sao điều đó không làm cho các dòng chảy đồng dạng?
:::
