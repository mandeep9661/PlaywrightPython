Feature: Order Transaction
  Test related to order Transaction

  Scenario Outline: Verify order success message shown in details page
    Given place the item order with <username> and <password>
    And the user is landing on page
    When I login to portal with <username> and <password>
    And navigate to order page
    And select the orderId
    Then order message is successfully display
    Examples:
      | username          | password  |
      | mkc9661@gmail.com | Maddy@123 |
