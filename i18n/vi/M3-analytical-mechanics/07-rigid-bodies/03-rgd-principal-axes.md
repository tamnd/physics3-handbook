---
title: Các trục quán tính chính
source: content/M3-analytical-mechanics/07-rigid-bodies/03-rgd-principal-axes.md
source_hash: "461ed84c"
translator: agent:m1ch12
reviewed_by: ""
---

Tenxơ quán tính là một bảng đối xứng gồm các số thực, nên nó có ba trục chính vuông góc với nhau (@sec:eig-symmetric). F4 đã tìm các trục ấy cho chiếc điện thoại quanh tâm của nó (@ex:tns-phone). Các trục này có vai trò gì đối với chuyển động? Mục này trả lời câu hỏi đó, và chỉ ra tính đối xứng của vật cho ta biết gì về các trục trước khi tính tổng nào. Mục cũng xét các trục thay đổi ra sao khi vật quay quanh một điểm không phải khối tâm.

## Vật trong hệ trục của chính nó

Trong hệ trục chính, tenxơ có dạng chéo. Ba phần tử $I_1$, $I_2$ và $I_3$ của nó là các **mômen quán tính chính**, và ta đánh số sao cho $I_1 \le I_2 \le I_3$. Trong hệ trục này năng lượng và mômen động lượng trở thành

$$ K = \tfrac12\bigl(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\bigr) , \qquad \mathbf{L} = (I_1\omega_1, I_2\omega_2, I_3\omega_3) . $$ {#eq:rgd-principal}

Không có số hạng chéo, giống như với các tọa độ chuẩn của @sec:sml-normal-coordinates. Mỗi thành phần của $\mathbf{L}$ là thành phần tương ứng của $\boldsymbol\omega$ nhân với mômen riêng của nó. Vì vậy $\mathbf{L}$ chỉ nằm dọc theo $\boldsymbol\omega$ khi $\boldsymbol\omega$ nằm dọc một trục chính, hoặc nằm trong mặt phẳng của hai mômen bằng nhau.

Điều này cho biết sự quay nào có thể kéo dài mà không cần trợ giúp. Cho vật quay quanh một điểm cố định mà không có mômen lực, hoặc bay tự do, để $\mathbf{L}$ giữ nguyên. Giả sử nó quay đều quanh một trục cố định trong phòng. Khi đó $\boldsymbol\omega$ cố định, vật quay quanh nó, và $\mathbf{L} = \mathsf{I}(t)\,\boldsymbol\omega$ theo @eq:rgd-room. Nếu $\boldsymbol\omega$ không phải trục chính, $\mathbf{L}$ quét quanh một mặt nón khi vật quay, như với chiếc đĩa lắp lệch. Điều đó cần một mômen lực. Vậy vật tự do chỉ có thể quay đều quanh một trục chính. Sự quay ấy có sống sót qua một dao động lắc nhỏ hay không là câu hỏi khác, và câu trả lời khá bất ngờ.

## Một quy tắc tam giác

Ba mômen có thể là ba số dương bất kì không? Không thể. Trong hệ trục chính,

$$ I_1 + I_2 - I_3 = \sum m\,(x_2^2 + x_3^2) + \sum m\,(x_1^2 + x_3^2) - \sum m\,(x_1^2 + x_2^2) = 2\sum m\,x_3^2 \ge 0 , $$ {#eq:rgd-triangle}

và điều tương tự đúng với mọi thứ tự của ba mômen. Mỗi mômen không lớn hơn tổng hai mômen kia, giống các cạnh của một tam giác. Quy tắc này trở thành đẳng thức chỉ với vật phẳng có toàn bộ khối lượng trong mặt phẳng $x_3 = 0$. Đó là định lí trục vuông góc của M1 (@eq:perpendicular-axis).

Chiếc điện thoại gần như phẳng. Các mômen của nó cho $I_1 + I_2 = \qty{3.852e-4}{kg m^2}$, so với $I_3 = \qty{3.835e-4}{kg m^2}$. Khoảng chênh nhỏ là $2\sum m\,x_3^2 = 2Mc^2/12$ với độ dày $c = \qty{7.8}{mm}$, tức là \qty{1.7e-6}{kg m^2}. Một bảng ba mômen vi phạm quy tắc này không thể thuộc về vật nào, nên quy tắc là một phép thử nhanh cho kết quả.

## Tính đối xứng cho biết gì

Nhiều khi ta gọi tên được các trục chính mà không cần tính tổng.

**Một mặt phẳng gương.** Giả sử phép phản xạ qua một mặt phẳng đi qua $O$ giữ nguyên vật. Khi đó đường thẳng vuông góc với mặt phẳng ấy là một trục chính. Đặt $x_3$ dọc đường thẳng đó. Mỗi phần tử khối lượng tại $(x_1, x_2, x_3)$ có một phần tử đối xứng tại $(x_1, x_2, -x_3)$, nên $I_{13} = -\sum m\,x_1x_3$ và $I_{23}$ bằng không. Cột thứ ba của $\mathsf{I}$ khi đó là $(0, 0, I_{33})$, nghĩa là $x_3$ là một vectơ riêng.

**Một trục quay đối xứng.** Giả sử phép quay một góc $120^\circ$ hoặc nhỏ hơn quanh một đường thẳng qua $O$ giữ nguyên vật. Lăng trụ tam giác, tấm vuông và bánh xe là những vật như vậy. Khi đó đường thẳng ấy là một trục chính, và hai mômen kia bằng nhau. Mặt cắt của elipxoit quán tính vuông góc với trục ấy là một elip, và phép quay phải biến nó thành chính nó. Một elip không phải đường tròn chỉ trùng lại chính nó qua các phép quay $180^\circ$. Vậy mặt cắt là đường tròn, và mọi đường thẳng vuông góc với trục đều là trục chính với cùng một mômen. Vật như vậy là một con quay đối xứng. Phép quay $180^\circ$ thì chưa đủ: một viên gạch có những phép quay như thế quanh cả ba trục mà có ba mômen khác nhau.

**Nhiều trục quay đối xứng.** Hình lập phương, xét quanh tâm, có các trục bậc bốn dọc theo cả ba cạnh. Mỗi trục cho hai mômen bằng nhau, nên cả ba mômen bằng nhau, và mọi đường thẳng qua tâm đều là trục chính với mômen $Ma^2/6$. Hình lập phương quay quanh đường chéo chính có cùng mômen với khi quay quanh trục song song với một cạnh. Về quán tính, nó là một quả cầu, dù trông chẳng giống chút nào.

## Một điểm không phải khối tâm

Vật thường quay quanh một điểm không phải khối tâm của nó: một bản lề, một chốt, cái góc mà bạn cầm. M1 đã dời trục của một mômen bằng định lí trục song song (@eq:parallel-axis). Cả tenxơ cũng dời theo cách đó.

::: derivation der:rgd-parallel (Quy tắc trục song song cho tenxơ)
Gọi $\mathbf{d}$ là vị trí của khối tâm nhìn từ điểm $O$. Viết vị trí mỗi phần tử khối lượng là $\mathbf{r} = \mathbf{d} + \mathbf{s}$, với $\mathbf{s}$ đo từ khối tâm. Khi đó $\sum m\,\mathbf{s} = \mathbf{0}$. Thay $\mathbf{r}$ vào các phần tử của @eq:rgd-energy:
$$ \sum m\,(r^2\delta_{ij} - x_ix_j) = \sum m\,\bigl[(d^2 + 2\mathbf{d}\cdot\mathbf{s} + s^2)\,\delta_{ij} - (d_i + s_i)(d_j + s_j)\bigr] . $$
Mọi số hạng chứa một thừa số $\mathbf{s}$ cộng lại bằng không, vì $\sum m\,\mathbf{s} = \mathbf{0}$. Các số hạng chứa $\mathbf{s}$ hai lần cho tenxơ quanh khối tâm, còn các số hạng chứa $\mathbf{d}$ hai lần cho $M(d^2\delta_{ij} - d_id_j)$.
:::

Kết quả là

$$ I^O_{ij} = I^\mathrm{cm}_{ij} + M\,(d^2\delta_{ij} - d_id_j) . $$ {#eq:rgd-parallel}

Phần thêm vào là tenxơ của một chất điểm khối lượng $M$ đặt tại khối tâm. Trên đường chéo nó cho quy tắc của M1: $Md^2$ trừ đi bình phương thành phần của $\mathbf{d}$ dọc theo trục. Ngoài đường chéo nó thêm các tích quán tính $-Md_id_j$, nên các trục chính quanh $O$ không nhất thiết song song với các trục chính quanh khối tâm. Chúng chỉ song song khi $\mathbf{d}$ nằm dọc một trong các trục chính quanh khối tâm. Chiếc điện thoại cầm ở một góc cho thấy các trục xoay đi (@fig:rgd-axes).

::: figure fig:rgd-axes {fig=m3-07-axes width=0.8}
Mặt chiếc điện thoại, với các trục chính quanh góc $O$. Trục có mômen nhỏ nhất lệch $21{,}8^\circ$ so với cạnh dài, gần với đường chéo của mặt máy, đường này lệch $25{,}9^\circ$ (nét đứt). Trục thứ hai nằm trong mặt máy, vuông góc với trục thứ nhất, và trục thứ ba xuyên qua màn hình. Hình elip là mặt cắt của elipxoit quán tính quanh $O$.
:::

::: example ex:rgd-phone-corner (Điện thoại cầm ở một góc)
*Bài toán.* Coi chiếc điện thoại của F4 là một khối hộp đồng chất có $M = \qty{171}{g}$ với các cạnh $a = \qty{147.6}{mm}$, $b = \qty{71.6}{mm}$ và $c = \qty{7.8}{mm}$. Quanh tâm, nó có $I_1 = \qty{7.39e-5}{kg m^2}$, $I_2 = \qty{3.11e-4}{kg m^2}$ và $I_3 = \qty{3.84e-4}{kg m^2}$. Bỏ qua độ dày khi đặt điểm, và tìm các trục chính và mômen chính quanh một góc của mặt máy.

*Ước lượng.* Nhìn từ góc máy, phần lớn khối lượng nằm gần đường chéo của mặt máy. Vậy trục có mômen nhỏ nhất phải nằm gần đường chéo ấy. Mômen của nó phải nhỏ, gần với mômen quanh đường chéo đi qua tâm.

*Lời giải.* Đặt $x_1$ dọc cạnh dài, $x_2$ dọc cạnh ngắn và $x_3$ xuyên qua màn hình, với gốc tại góc máy. Khối tâm nằm tại $\mathbf{d} = (a/2, b/2, 0) = (73{,}8; 35{,}8; 0)\,\unit{mm}$. Theo @eq:rgd-parallel, với $Md_1^2 = \qty{9.31e-4}{kg m^2}$ và $Md_2^2 = \qty{2.19e-4}{kg m^2}$,
$$ I^O_{11} = I_1 + Md_2^2 = \qty{2.93e-4}{kg m^2} , \qquad I^O_{22} = I_2 + Md_1^2 = \qty{1.243e-3}{kg m^2} , $$
$$ I^O_{12} = -Md_1d_2 = \qty{-4.52e-4}{kg m^2} , \qquad I^O_{33} = I_3 + M(d_1^2 + d_2^2) = \qty{1.534e-3}{kg m^2} . $$
Các phần tử $I^O_{13}$ và $I^O_{23}$ bằng không vì $d_3 = 0$. Vậy $x_3$ là một trục chính với mômen \qty{1.534e-3}{kg m^2}, còn hai trục kia nằm trong mặt máy. Mômen của chúng là các giá trị riêng của khối có các hàng $(2{,}931; -4{,}518)$ và $(-4{,}518; 12{,}427)$, theo đơn vị \qty{1e-4}{kg m^2}. Trung bình của đường chéo là 7,679 và nửa hiệu là 4,748. Vậy
$$ I^O = 7.679 \mp \sqrt{4.748^2 + 4.518^2} = 7.679 \mp 6.554 , $$
tức là \qty{1.125e-4}{kg m^2} và \qty{1.423e-3}{kg m^2}. Trục của mômen nhỏ hơn thỏa $(2{,}931 - 1{,}125)\,n_1 = 4{,}518\,n_2$, nên $n_2/n_1 = 0{,}400$, tức là lệch $21{,}8^\circ$ so với cạnh dài.

*Kiểm tra.* Chiếc điện thoại gần như phẳng. Vậy theo @eq:rgd-triangle hai mômen trong mặt máy phải cộng lại bằng mômen thứ ba: $1{,}125 + 14{,}233 = 15{,}358$, so với $15{,}34$, theo đơn vị \qty{1e-4}{kg m^2}. Mômen nhỏ gần với mômen \qty{1.19e-4}{kg m^2} quanh đường chéo qua tâm, như đã ước lượng. Vết tăng thêm $2Md^2 = \qty{2.30e-3}{kg m^2}$, đúng như @eq:rgd-parallel cho biết.
:::

Trục có mômen nhỏ nhất lệch khỏi đường chéo $4^\circ$. Nhìn từ góc máy, phần điện thoại bên kia đường chéo không phải bản sao của phần bên này. Vì vậy đường chéo không phải là một đường gương. Hãy giữ góc máy trong một khớp cầu và không để gì khác tác dụng. Khi đó điện thoại chỉ có thể quay đều quanh một trong ba trục này. Muốn nó quay quanh đường chéo, khớp phải cung cấp một mômen lực.

::: check chk:rgd-principal-axes
1. Một vật có thể có các mômen chính 1, 2 và 4, theo đơn vị nào đó, không? Còn 2, 3 và 5 thì sao?
2. Chỉ dùng các mặt phẳng gương, hãy gọi tên các trục chính của một tấm chữ nhật đồng chất quanh tâm của nó.
3. Một thanh đồng chất khối lượng $m$, chiều dài $l$ quay quanh một đầu. Dùng @eq:rgd-parallel để tìm tenxơ của nó quanh đầu ấy, với $x_1$ dọc theo thanh.
4. Vì sao các trục chính của hình lập phương quanh một đỉnh không song song với các cạnh của nó?
:::
