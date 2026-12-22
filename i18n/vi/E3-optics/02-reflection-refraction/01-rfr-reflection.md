---
title: Phản xạ
source: content/E3-optics/02-reflection-refraction/01-rfr-reflection.md
source_hash: "2ab0cbee"
translator: agent
reviewed_by: ""
---

Bạn thấy trang giấy vì nó hắt lại một phần ánh sáng chiếu vào nó. Trang giấy hắt ánh sáng về mọi hướng, nên bạn đọc được nó từ bất kì phía nào. Gương, mặt ao lặng hay ô cửa kính ban đêm chỉ hắt ánh sáng về một hướng, và khi đó bạn thấy một ảnh. Đó là hướng nào, và ảnh nằm ở đâu?

## Định luật phản xạ

Trang giấy và tấm gương chỉ khác nhau ở độ nhẵn. Bề mặt nhẵn ở thang bước sóng phản xạ chùm sáng song song thành chùm song song. Đó là phản xạ gương. Giấy hay bức tường sơn thì gồ ghề, với các mặt nhỏ nghiêng đủ mọi góc. Mỗi mặt nhỏ tuân theo cùng một quy tắc, nhưng gộp lại chúng hắt ánh sáng đi mọi hướng. Đó là phản xạ khuếch tán, và nhờ nó bạn thấy phần lớn các vật.

Vậy ta cần quy tắc cho một mặt nhẵn. Quy tắc này dùng ba đường: tia tới, tia phản xạ, và pháp tuyến của bề mặt tại điểm tia sáng gặp nó. Ta đo các góc từ pháp tuyến, không phải từ bề mặt.

::: definition def:rfr-law-of-reflection (Định luật phản xạ)
Theo **định luật phản xạ ánh sáng**, tia phản xạ nằm trong mặt phẳng chứa tia tới và pháp tuyến. Nó ở phía bên kia pháp tuyến. Góc phản xạ bằng góc tới,
$$ \theta_\mathrm{r} = \theta_\mathrm{i} . $$ {#eq:rfr-reflection}
:::

Định luật này đúng với mọi bước sóng và mọi vật liệu nhẵn, từ gương bạc tới mặt nước. Nhưng nó chỉ cho biết ánh sáng phản xạ đi đâu, chứ không cho biết bao nhiêu ánh sáng đi tới đó. Cửa kính phản xạ khoảng 4 phần trăm ánh sáng ở mỗi mặt, còn gương bạc khoảng 95 phần trăm. Chương 6 tìm các tỉ lệ này từ các trường.

Với hai hoặc ba gương nối tiếp nhau, cách viết gọn bằng vectơ sẽ có ích. Gọi $\hat{\mathbf{u}}$ là hướng của tia tới và $\hat{\mathbf{n}}$ là pháp tuyến đơn vị của gương. Phép phản xạ giữ nguyên thành phần của $\hat{\mathbf{u}}$ dọc theo bề mặt và đảo chiều thành phần dọc theo pháp tuyến:
$$ \hat{\mathbf{u}}' = \hat{\mathbf{u}} - 2(\hat{\mathbf{u}} \cdot \hat{\mathbf{n}})\,\hat{\mathbf{n}} . $$ {#eq:rfr-reflection-vector}
Đây là một ánh xạ tuyến tính của hướng, phép đối xứng qua mặt phẳng gương (math3:A1). Áp dụng hai lần, nó trả lại $\hat{\mathbf{u}}$.

## Ảnh trong gương phẳng

Khuôn mặt bạn thấy trong gương nằm ở đâu? Hãy bắt đầu với một nguồn điểm $P$ trước gương phẳng. Nó gửi tia sáng tới gương theo nhiều hướng. Mỗi tia phản xạ, kéo dài ra sau gương, đều đi qua cùng một điểm $P'$. Điểm này nằm trên pháp tuyến qua $P$, ở sau gương một khoảng bằng khoảng cách từ $P$ tới gương (@fig:rfr-mirror). Hai tam giác vuông trong hình có chung một cạnh và có các góc bằng nhau, nên chúng bằng nhau.

::: figure fig:rfr-mirror {fig=e3-02-mirror width=0.9}
(a) Định luật phản xạ: tia tới, pháp tuyến và tia phản xạ, với $\theta_\mathrm{r} = \theta_\mathrm{i}$. (b) Ảnh trong gương phẳng. Các tia từ điểm $P$ phản xạ trên gương rồi tới mắt. Kéo dài ra sau gương (nét đứt), chúng cùng đi qua điểm $P'$, ở sau gương một khoảng bằng khoảng cách từ $P$ tới gương.
:::

Với mắt, ánh sáng phản xạ như đến từ $P'$, nên mắt thấy ảnh ở đó. Nhưng không có ánh sáng nào tới $P'$, vì sau gương chẳng có gì. Màn đặt tại $P'$ vẫn tối. Ảnh mà ánh sáng chỉ có vẻ đến từ đó được gọi là ảnh ảo.

Mỗi điểm của vật có ảnh ở sau gương, cách gương đúng bằng khoảng cách từ điểm đó tới gương. Vì vậy ảnh có cùng kích thước với vật và cùng chiều. Thế nhưng tay phải trong gương lại trông như tay trái, vì ảnh bị đảo theo chiều sâu. Bàn tay chỉ vào gương có ảnh chỉ ngược lại về phía bàn tay. Gương không đổi trái thành phải. Nó đổi trước thành sau.

::: example ex:rfr-bathroom (Gương phòng tắm)
Bạn cao \qty{1.80}{m}, mắt ở dưới đỉnh đầu \qty{0.10}{m}, và bạn đứng trước gương treo tường, cách gương \qty{1.5}{m}. Ảnh của bạn ở cách bạn bao xa? Gương phải cao bao nhiêu để bạn thấy toàn thân, và phải treo ở đâu? Câu trả lời có thay đổi khi bạn lùi lại không?

*Ước lượng.* Ảnh ở sau gương xa bằng bạn ở trước gương, nên cách bạn khoảng \qty{3}{m}. Mỗi tia đi tới gương rồi quay về mắt, nên gương cần cao khoảng nửa chiều cao của bạn.

*Lời giải.* Ảnh ở sau gương \qty{1.5}{m}, nên cách mắt bạn \qty{3.0}{m}. Tia từ đỉnh đầu tới mắt bạn qua gương. Nó phản xạ ở độ cao chính giữa đầu và mắt, tại $(1{,}80 + 1{,}70)/2 = \qty{1.75}{m}$. Tia từ bàn chân phản xạ ở độ cao chính giữa sàn và mắt, tại $1{,}70/2 = \qty{0.85}{m}$. Vậy gương phải trải từ \qty{0.85}{m} tới \qty{1.75}{m} tính từ sàn: nó cao \qty{0.90}{m}, bằng nửa chiều cao của bạn. Khoảng cách tới gương không có mặt trong phép tính. Nếu bạn lùi lại, ảnh cũng lùi theo, và bạn vẫn thấy đúng phần đó của mình.

*Kiểm tra.* Độ cao ở chính giữa hai điểm là trung bình độ cao của chúng, và $0{,}90 = 1{,}80/2$. Kết quả không phụ thuộc khoảng cách, đúng như phải thế. Ở khoảng cách nào cũng vậy, mỗi điểm trên gương mà các tia dùng tới đều nằm ở độ cao chính giữa.
:::

## Hai gương và gương phản xạ góc

Tia phản xạ thay đổi thế nào khi gương quay? Hãy quay gương một góc $\alpha$ quanh một trục nằm trong mặt gương. Pháp tuyến quay góc $\alpha$, góc tới đổi đi $\alpha$, và góc phản xạ cũng đổi đi $\alpha$. Vậy tia phản xạ quay góc $2\alpha$. Gương quay của Foucault trong Chương 1 dùng sự nhân đôi này (@sec:lit-speed). Đòn bẩy ánh sáng của cân nhạy cũng vậy: nó biến một độ xoắn nhỏ thành độ dịch lớn của vệt sáng trên tường.

Giờ cho tia sáng lần lượt gặp hai gương. Mỗi gương đối xứng hướng của tia, và hai phép đối xứng gộp lại thành một phép quay. Nếu hai gương hợp với nhau góc $\beta$, tia ló bị quay góc $2\beta$ so với hướng ban đầu, dù góc tới là bao nhiêu. Hai gương đặt ở $90^\circ$ quay tia sáng $180^\circ$: nó quay về song song với chính nó (@fig:rfr-corner a). Theo dạng vectơ, gương thứ nhất đảo chiều thành phần $x$ của hướng, gương thứ hai đảo chiều thành phần $y$.

::: figure fig:rfr-corner {fig=e3-02-corner width=1}
(a) Hai gương đặt ở $90^\circ$. Tia gặp cả hai gương quay về song song với chính nó, với mọi góc tới. (b) Gương phản xạ góc, gồm ba gương vuông góc với nhau từng đôi một, như góc trong của một cái hộp. Tia gặp cả ba gương quay về song song với chính nó, từ bất kì hướng nào phía trước gương.
:::

Thêm gương thứ ba vuông góc với hai gương kia, bạn có gương phản xạ góc. Mỗi gương đảo chiều một trong ba thành phần của hướng, nên sau cả ba gương, hướng thành $-\hat{\mathbf{u}}$. Tia sáng quay về phía nguồn, dù nó tới từ hướng nào (@fig:rfr-corner b). Bạn chứng minh điều này trong @exr:rfr-corner-proof. Tấm phản quang đỏ của xe đạp là một dãy gương phản xạ góc nhỏ, nên ánh đèn ô tô quay về đúng người lái. Cũng vì thế, các gương phản xạ trên Mặt Trăng là các dãy gương phản xạ góc bằng thủy tinh (@sec:lit-speed). Gương phẳng đặt ở đó chỉ gửi xung trở lại nếu nó hướng đúng về Trái Đất.

::: check chk:rfr-reflection
1. Tia sáng gặp gương dưới góc $35^\circ$ so với pháp tuyến. Tìm góc giữa tia tới và tia phản xạ.
2. Bạn đi về phía gương với tốc độ \qty{1.0}{m/s}. Ảnh của bạn tiến lại gần bạn nhanh đến đâu?
3. Ảnh ngọn nến trên cửa kính ban đêm là ảnh thật hay ảnh ảo? Bạn có hứng được nó trên tờ giấy không?
4. Gương quay góc $0{,}50^\circ$. Vệt sáng phản xạ từ gương dịch đi bao nhiêu trên bức tường cách \qty{4.0}{m}?
5. Vì sao gương phản xạ góc gửi ánh sáng về đúng nguồn, còn gương phẳng chỉ làm vậy khi nó đối diện với nguồn?
:::
