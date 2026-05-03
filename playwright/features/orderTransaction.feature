Feature: Order Transaction
    Tests related to order Transactions


  Scenario Outline: Verify order success message shown in details page
    Given place the item order with <userEmail> and <userPassword>
    And the user is on landing page
    When I login to the portal with <userEmail> and <userPassword>
    And navigate to orders page
    And select the orderId
    Then order message is successfully displayed
    Examples:
      | userEmail                | userPassword |
      |udaymehrotra42@gmail.com  | Uday@123     |