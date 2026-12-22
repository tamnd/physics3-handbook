---
title: Phương pháp ma trận
source: content/M2-oscillations-and-waves/05-many-oscillators/01-chn-matrix.md
source_hash: "756fb087"
translator: agent:e1ch02
reviewed_by: ""
---

Khi một đoàn tàu hàng dài bắt đầu chạy, bạn nghe các móc nối giữa các toa lần lượt căng ra, từ đầu tàu đến toa cuối. Mỗi toa chỉ chịu lực của các móc nối ở hai đầu của chính nó. Một [chuỗi]{.idx key="chuỗi hạt"} $N$ vật nặng nối với nhau bằng lò xo cũng hoạt động như vậy. Trong mục này, ta viết các phương trình của chuỗi và gom chúng vào một ma trận, như Chương 4 đã làm với hai vật nặng (@sec:cpl-eigenvalues). Phương pháp này không phụ thuộc vào số vật nặng, nên máy tính có thể tìm các mode của mọi chuỗi. Mục tiếp theo tìm chúng bằng tay.

## Một chuỗi N vật nặng

::: model mod:chn-chain (Một chuỗi N vật nặng)
Đặt $N$ vật khối lượng $m$ thành một hàng trên một đường ray thẳng giữa hai bức tường cố định (@fig:chn-chain). Nối mỗi vật với các vật bên cạnh, và hai vật ngoài cùng với hai bức tường, bằng $N + 1$ lò xo giống nhau có độ cứng $\kappa$. Ở trạng thái cân bằng, các vật cách nhau một khoảng $a$, và không lò xo nào kéo một vật. Ta dùng các giả thiết của @mod:cpl-two-masses:

- mỗi lò xo tuân theo định luật Hooke trong phạm vi độ giãn khi chuyển động;
- các lò xo không có khối lượng, và không có ma sát hay lực cản;
- các vật chỉ chuyển động dọc theo đường ray.
:::

Độ cứng của một liên kết là $\kappa$, chữ cái Hi Lạp kappa. Từ chương này trở đi, chữ $k$ là số sóng của @sec:chn-dispersion, nên các lò xo cần một chữ cái khác.

Gọi $y_j$ là độ dịch chuyển của vật $j$ khỏi vị trí cân bằng của nó, dương về bên phải, với $j = 1, 2, \dots, N$. Lò xo giữa vật $j$ và vật $j + 1$ giãn một đoạn $y_{j+1} - y_j$, và nó kéo vật $j$ sang phải với lực $\kappa(y_{j+1} - y_j)$. Lò xo bên trái vật $j$ giãn một đoạn $y_j - y_{j-1}$, và nó kéo vật $j$ sang trái với lực $\kappa(y_j - y_{j-1})$. Định luật 2 Newton cho vật $j$ cho
$$ m\ddot y_j = \kappa(y_{j+1} - y_j) - \kappa(y_j - y_{j-1}) = \kappa(y_{j+1} - 2y_j + y_{j-1}). $$ {#eq:chn-chain}

::: figure fig:chn-chain {fig=m2-05-chain width=1}
(a) $N$ vật khối lượng $m$ giữa hai bức tường, nối với nhau bằng $N + 1$ lò xo có độ cứng $\kappa$, cách nhau một khoảng $a$ ở trạng thái cân bằng. Các độ dịch chuyển $y_j$ được đo từ vị trí cân bằng, dương về bên phải. (b) Hai lực nằm ngang tác dụng lên vật $j$, khi $y_{j+1} > y_j > y_{j-1}$. Các vật tưởng tượng 0 và $N + 1$ là hai bức tường.
:::

@eq:chn-chain cũng đúng cho hai vật ở hai đầu, nếu ta đặt
$$ y_0 = 0, \qquad y_{N+1} = 0. $$ {#eq:chn-fixed-ends}
Đây là các [điều kiện biên]{.idx key="điều kiện biên!hai đầu cố định"} của một chuỗi có hai đầu cố định: hai bức tường là các "vật" 0 và $N + 1$ không bao giờ chuyển động. Mọi chuỗi trong chương này đều có hai đầu cố định, trừ khi có nói khác. @sec:chn-symmetry nghiên cứu một vòng, là chuỗi không có đầu.

Mỗi vật chỉ chịu tác dụng của hai vật bên cạnh. Lực lên vật $j$ phụ thuộc vào hiệu giữa $y_j$ và trung bình của $y_{j-1}$ và $y_{j+1}$, nên một vật nằm trên đường thẳng nối hai vật bên cạnh không chịu lực nào.

::: check chk:chn-forces
Một chuỗi bốn vật với $\kappa = \qty{50}{N/m}$ có các độ dịch chuyển $y_1 = \qty{1.0}{cm}$, $y_2 = \qty{3.0}{cm}$, $y_3 = \qty{3.0}{cm}$ và $y_4 = \qty{1.0}{cm}$. Tìm lực tác dụng lên mỗi vật. Những vật nào bị kéo về phía vị trí cân bằng?
:::

## Ma trận độ cứng

Gom các độ dịch chuyển vào một cột $\mathbf{y} = (y_1, y_2, \dots, y_N)$. Khi đó $N$ phương trình @eq:chn-chain là phương trình ma trận $\mathsf{M}\ddot{\mathbf{y}} = -\mathsf{K}\mathbf{y}$ của @eq:cpl-matrix, với ma trận khối lượng $\mathsf{M} = m\mathsf{I}$ và [ma trận độ cứng]{.idx}
$$ \mathsf{K} = \kappa\begin{pmatrix} 2 & -1 & & & \\ -1 & 2 & -1 & & \\ & \ddots & \ddots & \ddots & \\ & & -1 & 2 & -1 \\ & & & -1 & 2 \end{pmatrix}. $$ {#eq:chn-stiffness}
Các chỗ trống là số không. Hàng $j$ chứa các hệ số của @eq:chn-chain với dấu đổi ngược: $2\kappa$ trên đường chéo và $-\kappa$ ở hai bên. Một ma trận mà các phần tử khác không chỉ nằm trên đường chéo và hai đường bên cạnh nó là [ma trận ba đường chéo]{.idx key="ma trận!ba đường chéo"}. @fig:chn-matrix-grid vẽ nó thành một lưới. Ma trận này đối xứng, vì lò xo giữa $j$ và $j + 1$ kéo cả hai vật với cùng một độ lớn lực.

::: figure fig:chn-matrix-grid {fig=m2-05-matrix-grid width=0.6}
Ma trận độ cứng của một chuỗi 8 vật, theo đơn vị $\kappa$, vẽ thành một lưới $8 \times 8$ ô vuông. Các ô trên đường chéo chứa 2, các ô ở hai bên đường chéo chứa $-1$, và mọi ô khác để trống, nghĩa là 0. Hàng 4 được viền: nó cho lực tác dụng lên vật 4 từ các vật 3, 4 và 5.
:::

Một mode là một chuyển động $\mathbf{y} = \mathbf{u}\cos(\omega t - \varphi)$ trong đó mọi vật dao động với cùng một tần số góc. Ở đây $\mathbf{u} = (u_1, \dots, u_N)$ là [dạng của mode]{.idx key="dạng mode"}. Chương 4 viết dạng này là $\mathbf{a}$, nhưng trong chương này $a$ là khoảng cách. Thay mode vào $\mathsf{M}\ddot{\mathbf{y}} = -\mathsf{K}\mathbf{y}$, và chia cho $m\cos(\omega t - \varphi)$:
$$ \frac{\mathsf{K}}{m}\,\mathbf{u} = \omega^2\,\mathbf{u}. $$ {#eq:chn-eigen}
Vậy $\omega^2$ là một [trị riêng]{.idx} của $\mathsf{K}/m$, và dạng $\mathbf{u}$ là một vectơ riêng. Một ma trận đối xứng cỡ $N \times N$ có $N$ trị riêng thực và $N$ vectơ riêng vuông góc với nhau từng đôi một (Math 3.0 A1 Đại số tuyến tính, [định lí phổ]{.idx}). Vậy chuỗi có đúng $N$ mode, không hơn và không kém.

::: example ex:chn-three (Ba vật nặng)
Tìm các mode của một chuỗi ba vật, và trả lời các câu hỏi của @fig:chn-predict.

*Ước lượng.* Hai vật có các tần số $\sqrt{\kappa/m}$ và $\sqrt{3\kappa/m}$, theo @eq:cpl-mode-1 và @eq:cpl-mode-2 với $k = k_\mathrm{c} = \kappa$. Với ba vật, ta chờ đợi một mode chậm hơn, trong đó mọi vật chuyển động cùng nhau, và một mode nhanh hơn, trong đó các vật kề nhau chuyển động ngược chiều.

*Lời giải.* Viết $\omega_0 = \sqrt{\kappa/m}$ và $w = \omega^2/\omega_0^2$, một số chỉ dùng trong ví dụ này. Khi đó @eq:chn-eigen đòi hỏi $\det(\mathsf{K}/\kappa - w\mathsf{I}) = 0$:
$$ \det\begin{pmatrix} 2 - w & -1 & 0 \\ -1 & 2 - w & -1 \\ 0 & -1 & 2 - w \end{pmatrix} = (2 - w)\left[(2 - w)^2 - 2\right] = 0. $$
Vậy $w = 2 - \sqrt2$, $2$ và $2 + \sqrt2$, và
$$ \omega_1 = 0.765\,\omega_0, \qquad \omega_2 = 1.414\,\omega_0, \qquad \omega_3 = 1.848\,\omega_0. $$
Với mỗi $w$, hàng thứ nhất cho $u_2 = (2 - w)u_1$. Sau đó hàng thứ hai cho $u_3 = u_1$ với $w = 2 \pm \sqrt2$, và $u_3 = -u_1$ với $w = 2$. Các dạng là $(1, \sqrt2, 1)$, $(1, 0, -1)$ và $(1, -\sqrt2, 1)$.

Đây là câu trả lời cho các câu hỏi của @fig:chn-predict. (a) Ba mode. (b) Cả ba cách bắt đầu đều là mode, nếu hạt giữa của (a) và của (c) lệch ra $\sqrt2$ lần so với các hạt ngoài. (c) Thứ tự là (a), (b), (c), và mỗi mode có nhiều hơn mode trước một lần đổi dấu. (d) Không, vì $(1, 1, 1)$ không phải là một vectơ riêng. Vật giữa sẽ không chịu lực nào, còn các vật ngoài thì có.
:::

@fig:chn-modes-n3 vẽ ba mode dưới dạng biểu đồ cột. Mode thấp nhất không đổi dấu lần nào, và mode cao nhất đổi dấu giữa mỗi cặp vật kề nhau. Quy tắc này đúng với mọi chuỗi, và mục tiếp theo cho thấy vì sao.

::: figure fig:chn-modes-n3 {fig=m2-05-modes-n3 width=1}
Ba mode của một chuỗi ba vật, dưới dạng các cột biểu diễn các độ dịch chuyển $u_1$, $u_2$ và $u_3$ của @ex:chn-three. Hai bức tường là các cột bằng không ở hai đầu. Mode 1 (trái) có tần số $0.765\,\omega_0$, mode 2 (giữa) $1.414\,\omega_0$ và mode 3 (phải) $1.848\,\omega_0$. Hãy đếm số lần đổi dấu trong mỗi mode.
:::

Với nhiều hơn ba hay bốn vật, máy tính tìm các trị riêng. Chương trình `chain` của @sim:chn-chain làm việc này cho mọi khối lượng và mọi lò xo.

::: simulation sim:chn-chain (Các mode của một chuỗi) {sim=chain}
Chương trình `chain` (sims/M2/chain) tìm các mode của một chuỗi dưới dạng các trị riêng và các vectơ riêng của ma trận của nó bằng các [phép quay Jacobi]{.idx}. Với một chuỗi đều có hai đầu cố định, nó so sánh chúng với công thức của @sec:chn-sine-modes, và chúng khớp đến $3 \times 10^{-14}\,\omega_0$ với $N$ đến 100. Nó cũng cho chuỗi chuyển động, dưới dạng tổng các mode và theo từng bước, và nó xử lí các khối lượng không bằng nhau, một vòng và một chuỗi hai loại khối lượng. Bạn chọn $N$, các khối lượng và cách bắt đầu.
:::

## Sợi dây xâu hạt

Các phương trình đó cũng mô tả một [sợi dây mang các hạt]{.idx key="dây!xâu hạt"} (@fig:chn-beaded-string). Các hạt khối lượng $m$ nằm cách nhau một khoảng $a$ trên một sợi dây có lực căng $F_\mathrm{T}$, buộc vào hai cột cố định. Các hạt chuyển động theo phương vuông góc với sợi dây, và bây giờ $y_j$ là độ dịch chuyển ngang của hạt $j$. Đoạn dây giữa các hạt có khối lượng không đáng kể, và trọng lực nhỏ so với lực căng.

Đoạn dây giữa hạt $j$ và hạt $j + 1$ tạo một góc nhỏ với đường nối hai cột, với độ dốc $(y_{j+1} - y_j)/a$. Với góc nhỏ, thành phần ngang của lực kéo của nó lên hạt $j$ là lực căng nhân với độ dốc, $F_\mathrm{T}(y_{j+1} - y_j)/a$. Đoạn bên trái kéo với lực $-F_\mathrm{T}(y_j - y_{j-1})/a$. Vậy hạt $j$ tuân theo @eq:chn-chain với
$$ \kappa = \frac{F_\mathrm{T}}{a}. $$ {#eq:chn-string-kappa}
Lực căng không thay đổi ở bậc nhất theo các góc nhỏ, nên mỗi đoạn dây hoạt động như một lò xo có độ cứng $F_\mathrm{T}/a$ đối với chuyển động ngang. Hai cột là hai đầu cố định của @eq:chn-fixed-ends. Bài thực hành ở @sec:chn-beaded-string dùng một sợi dây xâu hạt, vì bạn có thể nhìn thấy các mode của nó.

::: figure fig:chn-beaded-string {fig=m2-05-beaded-string width=1}
(a) Một sợi dây có lực căng $F_\mathrm{T}$ giữa hai cột mang $N$ hạt khối lượng $m$, cách nhau một khoảng $a$. (b) Hạt $j$, với các lực kéo của hai đoạn dây ở hai bên. Mỗi lực kéo có độ lớn $F_\mathrm{T}$, và thành phần ngang của nó bằng $F_\mathrm{T}$ nhân với độ dốc của đoạn dây đó. Các độ dịch chuyển ngang được vẽ lớn hơn nhiều so với trong chuyển động.
:::

::: check chk:chn-kappa
Các đai ốc \qty{10}{g} nằm cách nhau \qty{10}{cm} trên một sợi dây có lực căng \qty{20}{N}. Tìm $\kappa$ và $\omega_0 = \sqrt{\kappa/m}$.
:::
